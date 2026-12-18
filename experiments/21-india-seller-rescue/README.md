# India Seller Rescue

A working prototype for Indian WhatsApp/Instagram sellers who take UPI and COD
orders in chat. Muse launched in India on 2026-12-16 (iOS and WhatsApp first,
Android later), so this pack moved from "pre-launch stockpile" to prototype.

It turns orders and payment details into a **PACK / HOLD / STOP** list, with
reasons, next actions, Hinglish message drafts, and a CSV order sheet.

## Try it now (no install)

On WhatsApp/iOS Muse, skip the folder copy: paste the prompt in
[TRY-IT-NOW.md](TRY-IT-NOW.md) and run its 5 synthetic orders
(expected PACK 1 / HOLD 2 / STOP 2).

## Run the sample

```bash
python3 india_seller_rescue.py sample_input.json .
```

Outputs: `india-seller-rescue-report.md`, `india-order-sheet.csv`
Synthetic sample result (2026-12-17): PACK 2 / HOLD 1 / STOP 7 out of 10.

## What it checks

- Screenshot-only UPI payments (a green tick on the buyer's phone is not proof)
- Whether the seller found the exact credit in their own bank/UPI history
- 12-digit UTR presence, filler sequences (e.g. 123456789012), and UTR reuse
  across orders (an old payment shown again)
- Pending/processing payments that can reverse without crediting the seller
- Amount mismatches and recipient name / UPI ID mismatches
- Overpay-and-refund requests
- "Enter your UPI PIN / accept the collect request to receive money" scams —
  receiving never needs a PIN
- Rush pressure ("jaldi bhejo")
- COD completeness: 10-digit mobile, 6-digit pincode, address, confirmation
- Previous RTO/refused parcels without an advance covering shipping

## Honest limit

This prototype does **not** connect to any bank or UPI app and cannot prove
money arrived. A prepaid order becomes PACK only after the seller confirms
the exact credit, with a matching UTR, in their own history. The value is in
catching mismatches and stopping risky shipments before packing.

## Status

Published early because Muse launched in India on 2026-12-16. Validation so
far is synthetic-sample only: no Indian seller has tested it yet and the
Hinglish drafts have not had a native-speaker check. Seller testers welcome —
open an Issue with what broke (no real customer data, please).

## Distribution entrance (decided before building, 2026-12-17)

1. WhatsApp/Instagram seller communities and reseller Facebook groups
   (the Meesho-style reseller world sells through WhatsApp + Facebook groups)
2. Indian seller-education creators who already teach fake-screenshot checks
3. A short Hinglish demo post showing PACK/HOLD/STOP on synthetic orders

Install: copy this folder into your Muse
`~/workspace/custom-skills/india_seller_rescue/`, or just run the sample
script above.
