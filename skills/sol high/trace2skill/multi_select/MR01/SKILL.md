---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Classify the booking on all five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`. Compare successful final `on` lists for matching profiles regardless of starting settings. A successful final list is the exact target: listed IDs must be on and every other catalog ID off, including devices that were never touched. For example, R12 step 5 gives `[a,b,c,e]` when only presentation and training are true. R17 step 4 gives `[a,b,c,d,e]` when only presentation, remote attendance, and large meeting are true; `c` and `e` were untouched. R20's final list includes all of `a` through `f`, including untouched `b`, `d`, and `f`.

A historical reward of 1 confirms the applied setting for that device and profile, whether on or off. R01 steps 1–3 confirm `a` on and `d` and `x` off. A reward of 0 identifies a target only on the first successful change that actually moves a switch away from its known starting state: the new setting would have earned 1 if correct, so the starting setting was correct. In R15, step 4 first moved `f` from on to off and earned 0, confirming `f` should stay on. Other zeros, including no-ops, rejected calls, later toggles, and submission, do not label a device. A successful submission can earn 0 and still establish the complete target, as in R17. A failed submission rules out the complete submitted list for that profile but does not by itself identify a wrong switch.

Use confirmed settings from failed traces without treating their final lists as targets. R02 step 1 confirmed `a` on and R03 step 4 confirmed `e` on, but the submissions left those devices off. R06 step 3 confirmed `x` off and R07 step 5 confirmed `y` off, but the submissions left those devices on. R10 steps 1–3 confirmed `a` on and `d` and `x` off; the failed final `[a,b]` does not establish whether `b` was extra, a required device was missing, or both. Likewise, the partial confirmations in R11, R14, R18, and R19 do not settle unconfirmed devices.

If no successful record matches all five attributes, evaluate each catalog device independently. Consider always-on, always-off, and every Boolean rule over one or two attributes. Retain the rules consistent with all confirmed settings for that device. Infer its current setting only if at least one rule fits and all fitting rules agree for this booking. Otherwise, leave it unresolved and seek a distinguishing record; do not default to off or to the starting setting. A single profile does not establish a venue-wide rule: presentation and remote attendance were both true in R16, so that episode alone cannot distinguish their effects.

## Procedure

1. Determine the target for every catalog ID before switching. Cite the supporting successful final list or historical episode and step for each proposed change. For an inferred setting, explain how the evidence-backed rule applies to the current booking. Live rewards are hidden; do not probe for them.
2. Compare the complete current and target `on` lists as sets. If they already match, call `ready({})` immediately. Otherwise, while `status` is `open`, use one `set_device` call per mismatch: one catalog ID and JSON `true` for a missing required device or `false` for an extra. Leave matching switches alone, as R09 did with `b`.
3. After each call, check `ok`, `status`, `calls_left`, and the complete returned `on` list. Recompute the remaining mismatches from that list. If `ok` is false, read the error before retrying: no switch changed, but the call still counts. Reserve one of the 12 calls for `ready({})`.
4. Submit only while open, when no device target is unresolved and the latest full list has no missing or extra IDs. Confirm readiness only after `ready({})` returns `ok: true` and `status: ready`. That response confirms submission, not the hidden task grade.
