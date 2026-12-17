---
name: india-seller-rescue
description: Turn WhatsApp/Instagram seller chats and UPI payment screenshots into a pack/hold/stop list for Indian online sellers. Use when a seller sends orders, UPI/UTR details, COD details, or asks what is safe to ship today.
---

# India Seller Rescue

## Outcome

Do not hand the seller another checklist. Produce three lists:

- **PACK** — safe to pack now
- **HOLD** — missing confirmation or details
- **STOP** — payment or fraud risk; do not ship

For every order, show the reason, next action, and a ready-to-send Hinglish
message.

## Inputs

Accept pasted chats, screenshots, order lists, spreadsheets, and payment
details. Extract only what is present: buyer, item, total, payment method,
payment amount, UTR, payment status, phone, address, city, pincode, COD
confirmation, previous RTO, rush pressure, overpay/refund requests, and any
request for the seller to enter a UPI PIN or accept a collect request.

Ask one question when it changes the decision: **"Kya exact amount aapki apni
bank/UPI history mein credit dikha, UTR ke saath?"**

## Hard rules

- A screenshot is not payment. Neither is a green tick or a sound from the
  buyer's phone.
- Never mark a prepaid order PACK unless the seller found the exact credit,
  with a matching 12-digit UTR, in their own bank/UPI history.
- Never claim to have verified a bank or UPI account.
- Receiving money never needs a UPI PIN. Flag PIN/collect-request asks as STOP.
- Flag pending payments, amount mismatches, recipient mismatches, filler or
  reused UTRs, overpay/refund requests, rush pressure, incomplete COD
  details, unconfirmed COD orders, and previous RTO without advance.
- Do not ask for OTP, PIN, password, or full account credentials.
- Do not publish buyer names, addresses, phone numbers, or screenshots.

## Workflow

1. Convert the input into structured orders. Leave missing fields missing.
2. Run `india_seller_rescue.py` when structured data is available.
3. Present PACK / HOLD / STOP first, then reasons and message drafts.
4. Update the order sheet with decision, UTR, next action, and tracking.
5. End with today's pack list and the orders that must not ship.

## Message tone

Short, polite Hinglish. Firm without accusing the buyer of fraud. Say what
was checked, what is missing, and what happens next.
