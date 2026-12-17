# India 30 Prompts — copy, paste, get work done

30 prompts written for how India actually uses Muse: WhatsApp selling, UPI
and COD checks, household money, exams, job applications, travel, and
English/Hinglish rewriting. See [prompts.md](prompts.md).

Every prompt that touches sending, paying or posting tells Muse to stop and
ask first. Keep that line in — it's the difference between a draft and a
mistake sent to a customer.

## Synthetic-sample test (2026-12-17)

We ran 3 of the 30 on invented inputs (synthetic samples, not real users):

- **Prompt 1 (order triage)** on 4 invented WhatsApp orders: correctly kept
  a screenshot-only UPI order out of PACK and flagged a missing pincode.
  Needed one follow-up: it didn't ask for the UTR until reminded.
- **Prompt 7 (subscriptions)** on 6 invented plans: found 2 overlaps and
  priced them yearly. It suggested cancelling — the "do not cancel" line
  held, nothing was cancelled.
- **Prompt 27 (Hinglish rewrite)** on an invented seller message: output
  read natural, but one phrase was more formal than a seller would type.
  Native-speaker check still pending.

Honest limits: 27 of 30 prompts are untested, all testing is synthetic, and
Hinglish quality has had no native-speaker review. Testers welcome — open
an Issue with what broke, no real customer data please.

Install as a skill by copying this folder into your Muse
`~/workspace/custom-skills/india_30_prompts/`, or just use prompts.md.
