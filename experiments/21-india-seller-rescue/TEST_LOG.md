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

## 2026-12-18 edge cases (6 synthetic orders, edge_cases.json)

Result: **PACK 0 / HOLD 4 / STOP 2**. Original sample re-run unchanged:
PACK 2 / HOLD 1 / STOP 7.

- STOP: amount off by ₹1; PIN/collect-request scam even with credit claimed.
- HOLD: previous RTO with advance taken but advance/shipping amounts not
  recorded; credit seen but UTR not recorded; COD complete but unconfirmed;
  payment verified but mobile number invalid.
- Bug found and fixed: HOLD drafts for "UTR not recorded" and "shipping
  details incomplete" wrongly told the buyer no credit was seen. Drafts now
  ask for the UTR / correct shipping details, and the RTO-advance draft no
  longer re-asks for confirmation already given.
- Added TRY-IT-NOW.md: zero-install copy-paste prompt for WhatsApp/iOS Muse
  (India entry is WhatsApp-first, Android app not out), with a 5-order
  synthetic check (expected PACK 1 / HOLD 2 / STOP 2) so a tester can verify
  in one paste. Still no Indian seller test, no native Hinglish check.
