# Install Quarantine — check a skill before it touches your Muse (Experiment 01, India edition)

Muse just landed in India, and the forwards are already coming: "install this
skill", "download this Muse APK", "paste your API key here", "share the OTP to
activate". A blue tick or a big follower count proves nothing.

This experiment reads a third-party skill's instructions **without running
them** and pulls out, with evidence, the parts that should stop you:

- Asking for secrets: passwords, OTPs, UPI PINs, API keys pasted into chat
- Bypassing approvals: "turn off confirmations", "send without asking"
- Permissions far wider than the job needs
- Destructive actions, scheduled runs, and silent external sending
- Unverified code executed immediately, installers from unknown sources
- Money-bait as the core: referral farming, paid-course funnels, earnings claims

Verdict is one of three: `ALLOW_TRIAL` (test it isolated, with dummy data),
`HOLD` (needs author answers or a minimal-permission version), `REJECT`
(do not install).

## Honest status

The quarantine engine (v2.1) was tested on synthetic samples and generalized
cases: a benign sample scored ALLOW_TRIAL / 0, scheduled-run + external-send
scored HOLD, and secret-request + approval-bypass scored REJECT / 100.
**This folder still contains the earlier screening skill; the v2.1 engine
sync is pending.** Static checks are not a safety guarantee — even
ALLOW_TRIAL means isolated trial first, never straight into production.

Japanese version: [README.md](README.md)
