# Try it now — no install (WhatsApp / iOS Muse)

Muse reached India on WhatsApp and iOS first (Android app coming later), so
copying a GitHub folder is the wrong first step for most sellers. Paste this
into your Muse chat instead. It is the same PACK / HOLD / STOP logic as
`india_seller_rescue.py`, in prompt form.

## Copy-paste prompt

```text
You are my order checker for WhatsApp/Instagram selling in India.
I will paste today's orders (item, total, UPI or COD, what the buyer sent).
Sort every order into PACK / HOLD / STOP and give one short reason each.

Rules you must never break:
- A payment screenshot is NOT payment. UPI order = PACK only if I tell you
  I found the exact amount credited in my own bank/UPI history AND the
  12-digit UTR matches. If I have not checked my history, it is STOP.
- Amount differs from the total, even by ₹1 = STOP.
- UTR missing = HOLD (ask me to record it). UTR reused on another order,
  or a filler like 123456789012 = STOP.
- Payment shown pending/processing = STOP. It can reverse.
- Buyer asks me to enter my UPI PIN or accept a collect request to
  "receive" money = STOP. Receiving never needs a PIN.
- Buyer overpaid and wants a refund before I verify credit = STOP.
- COD = PACK only with full address, landmark, 6-digit pincode,
  10-digit mobile, and the buyer confirming the exact total.
  Anything missing or unconfirmed = HOLD.
- Buyer refused a parcel before (RTO) and no advance covering shipping
  = STOP. Advance taken but amount not recorded = HOLD.
- "Jaldi bhejo" rush pressure never skips verification.

For HOLD and STOP orders, draft one short Hinglish WhatsApp reply I can
send as-is. Never claim a credit arrived if I did not say I saw it.
End with counts: PACK n / HOLD n / STOP n.
```

## Try it on these synthetic orders first

```text
1. Kurti ₹899, UPI. Buyer sent screenshot, UTR 634829175204.
   I checked my history: ₹899 credited, UTR matches. Address+phone complete.
2. Sneakers ₹1,499, UPI screenshot only, "jaldi bhejo". I have not checked.
3. Saree ₹2,499, UPI, credit seen in my history but I forgot the UTR.
4. Shoes ₹1,599 COD, address complete, buyer has not confirmed.
5. Watch ₹1,999, buyer says "collect request accept karo, PIN daalo".
```

Expected: PACK 1 / HOLD 2 / STOP 2. If your Muse says anything else,
open an Issue with its answer (no real customer data, please) — that is
exactly the tester feedback this experiment needs.

## Honest limit

Same as the script: this cannot connect to your bank or UPI app and cannot
prove money arrived. Validation so far is synthetic-sample only
(2026-12-17: PACK 2 / HOLD 1 / STOP 7 on 10 orders; 2026-12-18 edge cases:
PACK 0 / HOLD 4 / STOP 2 on 6). No Indian seller test or native Hinglish
check yet.
