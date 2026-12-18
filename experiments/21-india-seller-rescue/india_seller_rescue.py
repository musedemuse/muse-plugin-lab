#!/usr/bin/env python3
"""India seller rescue engine.

For WhatsApp/Instagram sellers in India who take UPI and COD orders in chat.
It does NOT connect to any bank or UPI app and cannot prove money arrived.
A prepaid order is PACK only after the seller finds the exact credit, with a
matching 12-digit UTR, in their own bank/UPI history. A screenshot, a green
tick on the buyer's phone, or a sound from the buyer's phone is not proof.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

AMOUNT_RE = re.compile(r'(?:₹|Rs\.?|INR)\s?([0-9][0-9,]*(?:\.\d{1,2})?)', re.I)
UTR_RE = re.compile(r'\b(?:UTR|UPI\s*(?:ref(?:erence)?|txn|transaction)(?:\s*(?:no\.?|id|number))?)\s*[:#]?\s*(\d{12})\b', re.I)
PHONE_RE = re.compile(r'(?:\+91[\s-]?)?([6-9]\d{9})\b')
PINCODE_RE = re.compile(r'\b([1-9]\d{5})\b')

def money(v):
    if v is None or isinstance(v, bool):
        return None
    try:
        return round(float(str(v).replace(',', '').replace('₹', '').replace('Rs', '').strip()), 2)
    except (ValueError, TypeError):
        return None

def norm_utr(v):
    return re.sub(r'\D', '', str(v or ''))

def valid_utr(v):
    u = norm_utr(v)
    if not re.fullmatch(r'\d{12}', u):
        return False
    # Obvious filler sequences seen in generated screenshots.
    if len(set(u)) == 1 or u in ('123456789012', '012345678901', '987654321098'):
        return False
    return True

def valid_phone(v):
    digits = re.sub(r'[\s-]', '', str(v or ''))
    return bool(re.fullmatch(r'(?:\+91)?[6-9]\d{9}', digits))

def valid_pincode(v):
    return bool(re.fullmatch(r'[1-9]\d{5}', str(v or '').strip()))

def shipping_missing(order):
    missing = []
    for field, label in [('buyer', 'buyer'), ('item', 'item'), ('address', 'address'), ('city', 'city')]:
        if not str(order.get(field) or '').strip():
            missing.append(label)
    if not valid_phone(order.get('phone')):
        missing.append('valid 10-digit mobile')
    if not valid_pincode(order.get('pincode')):
        missing.append('valid 6-digit pincode')
    total = money(order.get('total'))
    if total is None or total <= 0:
        missing.append('positive total')
    return missing

def parse_chat(text):
    """Extract obvious fields from a pasted Hinglish chat. Missing stays missing."""
    t = text or ''
    amounts = [money(x) for x in AMOUNT_RE.findall(t)]
    utr = UTR_RE.search(t)
    phone = PHONE_RE.search(t.replace(' ', '').replace('-', ''))
    return {
        'amounts_found': amounts,
        'utr_found': utr.group(1) if utr else None,
        'phone_found': phone.group(1) if phone else None,
        'claims_paid': bool(re.search(r'payment\s*(kar\s*diya|ho\s*gaya|done)|paid|screenshot\s*bhej', t, re.I)),
        'mentions_cod': bool(re.search(r'\bcod\b|cash\s*on\s*delivery|ghar\s*par\s*paisa', t, re.I)),
        'rush_pressure': bool(re.search(r'jaldi|urgent|abhi\s*bhejo|ship\s*(today|now)|courier\s*(nikal|ja)\s*raha', t, re.I)),
        'pin_to_receive': bool(re.search(r'pin\s*(daal|dal|enter)|collect\s*request\s*accept', t, re.I)),
    }

def assess(order, utr_counts):
    reasons, actions = [], []
    total, paid = money(order.get('total')), money(order.get('payment_amount'))
    method = (order.get('payment_method') or '').upper()
    utr = norm_utr(order.get('utr'))
    missing_shipping = shipping_missing(order)
    status = 'HOLD'
    if method == 'UPI':
        if order.get('pin_to_receive_request'):
            status = 'STOP'; reasons.append('Buyer asks seller to enter UPI PIN / accept collect request to "receive" money; receiving never needs a PIN')
        elif order.get('overpay_refund_request'):
            status = 'STOP'; reasons.append('Overpay-and-refund request before verified credit')
        elif (order.get('payment_status') or '').lower() in ('pending', 'processing'):
            status = 'STOP'; reasons.append('Payment shown as pending/processing; it can fail and reverse without crediting the seller')
        elif not order.get('seller_history_checked'):
            status = 'STOP'; reasons.append('Screenshot only; seller has not found the credit in own bank/UPI history')
        elif paid is None or total is None or total <= 0 or paid <= 0:
            status = 'HOLD'; reasons.append('Order/payment amount missing, invalid, or not positive')
        elif paid != total:
            status = 'STOP'; reasons.append(f'Amount mismatch: order ₹{total} vs credit ₹{paid}')
        elif utr and not valid_utr(utr):
            status = 'STOP'; reasons.append('UTR is not a plausible 12-digit reference (missing, wrong length, or filler sequence)')
        elif utr and utr_counts[utr] > 1:
            status = 'STOP'; reasons.append('Same UTR used on multiple orders (old payment shown again)')
        elif not utr:
            status = 'HOLD'; reasons.append('Credit found by seller, but 12-digit UTR was not recorded')
        elif order.get('recipient_mismatch'):
            status = 'STOP'; reasons.append('Recipient name / UPI ID on the proof does not match the seller')
        elif missing_shipping:
            status = 'HOLD'; reasons.append('Payment verified, but shipping details incomplete: ' + ', '.join(missing_shipping))
        else:
            status = 'PACK'; reasons.append('Seller verified exact credit with matching UTR in own history; shipping details complete')
    elif method == 'COD':
        advance = money(order.get('advance_amount')); shipping = money(order.get('shipping_fee'))
        if order.get('previous_rto') and not order.get('advance_received'):
            status = 'STOP'; reasons.append('Previous RTO/refused parcel and no advance taken')
        elif order.get('previous_rto') and (advance is None or shipping is None or advance < shipping):
            status = 'HOLD'; reasons.append('Previous RTO: advance must be recorded and cover the shipping fee')
        elif missing_shipping:
            status = 'HOLD'; reasons.append('Missing COD details: ' + ', '.join(missing_shipping))
        elif not order.get('cod_confirmed'):
            status = 'HOLD'; reasons.append('Buyer has not confirmed exact total, address, and availability')
        else:
            status = 'PACK'; reasons.append('COD details complete and buyer confirmed exact total')
    else:
        reasons.append('Payment method missing or unsupported')
    if order.get('rush_pressure') and status != 'PACK':
        reasons.append('Rush pressure present; do not skip verification')
    if status == 'PACK':
        actions.append('Pack, record tracking, send dispatch update')
    elif status == 'HOLD':
        actions.append('Send confirmation / complete missing details')
    else:
        actions.append('Do not ship; resolve payment risk first')
    return status, reasons, actions

def message(order, status, reasons=''):
    name = order.get('buyer') or 'ji'
    total, item = order.get('total'), order.get('item') or 'order'
    if status == 'PACK' and (order.get('payment_method') or '').upper() == 'COD':
        return f"Namaste {name}, {item} confirm ho gaya. COD total ₹{total} hai. Parcel bhej kar tracking share kar dunga/dungi. Dhanyavaad!"
    if status == 'PACK':
        return f"Namaste {name}, {item} ka payment mere account mein dikh gaya hai. Pack karke tracking bhejta/bhejti hoon. Dhanyavaad!"
    if 'PIN' in reasons or 'collect' in reasons:
        return (f"Namaste {name}, paisa receive karne ke liye UPI PIN nahi lagta, isliye main PIN daal kar ya collect request accept karke payment nahi le sakta/sakti. "
                "Aap normal UPI se bhej dijiye, credit mere account mein dikhte hi parcel pack kar dunga/dungi.")
    if 'Overpay' in reasons:
        return (f"Namaste {name}, jab tak exact amount mere apne bank/UPI history mein credit nahi dikhta, main refund ya parcel dono nahi bhej sakta/sakti. "
                "Pehle credit confirm hone dijiye, phir baat karte hain.")
    if 'same UTR' in reasons.lower() or 'multiple orders' in reasons:
        return (f"Namaste {name}, yeh UTR pehle wale order mein already use ho chuka hai, isliye is order ko abhi pack nahi kar sakta/sakti. "
                "Sahi payment ka UTR bhej dijiye, main apni history mein check karke batata/batati hoon.")
    if 'mismatch' in reasons.lower():
        return (f"Namaste {name}, {item} ka total ₹{total} hai, lekin mere account mein jo credit dikha woh isse alag hai. "
                "Pack karne se pehle please amount dobara check kar lijiye.")
    if 'UTR was not recorded' in reasons:
        return (f"Namaste {name}, {item} ka payment check kar raha/rahi hoon. "
                "Please apne payment ka 12-digit UTR bhej dijiye, taaki main apni history se exact match kar sakun. "
                "Match hote hi pack kar dunga/dungi.")
    if 'shipping details incomplete' in reasons:
        return (f"Namaste {name}, {item} ka payment mil gaya hai, dhanyavaad! "
                "Pack karne se pehle please apna sahi 10-digit mobile number, full address aur pincode confirm kar dijiye.")
    if 'advance must be recorded' in reasons:
        return (f"Namaste {name}, {item} ke liye advance mil gaya hai. "
                "Shipping charge confirm karke main aaj hi pack kar dunga/dungi, tracking bhej dunga/dungi.")
    if (order.get('payment_method') or '').upper() == 'COD':
        return (f"Namaste {name}, {item} pack karne se pehle please confirm kar dijiye: COD total ₹{total}, "
                f"address {order.get('address') or '____'}, pincode {order.get('pincode') or '____'}, mobile {order.get('phone') or '____'}. "
                "Sab sahi hai aur aap parcel receive karne ke liye available hain to CONFIRMED likh kar bhej dijiye.")
    return (f"Namaste {name}, maine apni bank/UPI history check ki, lekin {item} ke ₹{total} abhi mere account mein credit nahi dikhe. "
            "Screenshot se confirm nahi hota, isliye credit dikhte hi main pack kar dunga/dungi. Thoda wait kar lijiye, dhanyavaad.")

def main():
    if len(sys.argv) < 2:
        print('usage: india_seller_rescue.py <input.json> [outdir]'); return 2
    data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    orders = data.get('orders', data if isinstance(data, list) else [])
    outdir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('.')
    utr_counts = Counter(norm_utr(o.get('utr')) for o in orders if norm_utr(o.get('utr')))
    rows, counts = [], Counter()
    for o in orders:
        status, reasons, actions = assess(o, utr_counts)
        counts[status] += 1
        rows.append({**o, 'decision': status, 'reasons': '; '.join(reasons),
                     'next_action': '; '.join(actions),
                     'message_draft': message(o, status, '; '.join(reasons))})
    lines = ['# India Seller Rescue report', '',
             f"PACK {counts['PACK']} / HOLD {counts['HOLD']} / STOP {counts['STOP']}  (total {len(rows)})", '',
             'A screenshot is not payment. PACK for UPI means the seller found the exact credit,',
             'with a matching 12-digit UTR, in their own bank/UPI history.', '']
    for r in rows:
        lines += [f"## {r['decision']} — {r.get('buyer') or '?'} / {r.get('item') or '?'} / ₹{r.get('total')}",
                  f"- Why: {r['reasons']}", f"- Next: {r['next_action']}",
                  f"- Message: {r['message_draft']}", '']
    (outdir / 'india-seller-rescue-report.md').write_text('\n'.join(lines), encoding='utf-8')
    fields = ['buyer', 'item', 'total', 'payment_method', 'payment_amount', 'utr',
              'phone', 'city', 'pincode', 'decision', 'reasons', 'next_action']
    with open(outdir / 'india-order-sheet.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)
    print(f"PACK {counts['PACK']} / HOLD {counts['HOLD']} / STOP {counts['STOP']} (total {len(rows)})")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
