# India Seller Rescue — test log

## 2026-12-17 synthetic sample (10 orders)

Result: **PACK 2 / HOLD 1 / STOP 7**

- PACK: UPI order with exact credit + matching 12-digit UTR confirmed by the
  seller in their own history; COD order with complete details + confirmation.
- HOLD: COD order missing address, valid mobile, and valid pincode.
- STOP: screenshot-only with rush pressure; filler UTR (123456789012);
  overpay-and-refund request; UTR reused from another order; PIN/collect-
  request scam; pending payment; previous RTO with no advance.

Chat parsing checks (Hinglish): "payment kar diya, screenshot bhej diya,
jaldi bhejo. UTR 634829175204, Rs 899" → amount, UTR, paid claim, and rush
all detected (a UTR regex bug with the space after the label was found and
fixed during this test). COD and PIN-scam phrases detected.

## Not yet validated

- No Indian seller has run this on real orders.
- Hinglish message drafts have not had a native-speaker check.
- No bank/UPI connection; the engine cannot prove a credit arrived.

Gate call (2026-12-17): gate 1 partial (synthetic measurement only, concrete
problem, showable result), gate 2 not yet (distribution entrance decided but
no community contact, no local validation). Do not publish or announce yet.
