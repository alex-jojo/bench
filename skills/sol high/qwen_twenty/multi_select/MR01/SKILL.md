<trajectory_skill id="R01">
# Set up the room for the booking

**Confirmed rule for this booking profile:** When there is no presentation, no remote attendance, and no training, and a small group will split into breakout groups, the exact target on-list is `["a","b"]`. In **R01**, turning `a` on and turning `d` and `x` off each earned reward 1 (steps 1–3). `b` started on and stayed on. The successful `ready` submission (step 4) confirms that `b` belongs on and every other catalog device belongs off, even if it was never touched. This target applies to the same booking profile regardless of starting state.

**Do not generalize from one booking.** R01 rules out *never on* for `a` and `b`, and *always on* for every other device. It does not establish that `a` and `b` are always on or that the others are never on. For example, `a` could be always on or depend on breakout groups; `d` could be never on or turn on for presentations. For a different booking profile, keep all per-device rules using at most two attributes that fit the evidence until more records distinguish them.

**Apply a confirmed target:** Change only mismatched switches, one at a time, and verify each updated on-list. Reserve one call for `ready`; submit immediately if the starting list already matches. In historical records, a rewarded correction establishes that switch’s target even if the episode later fails. A zero reward or a failed submission alone does not identify a wrong switch.
</trajectory_skill>

<trajectory_skill id="R02">
## Provisional room-setup skill

For bookings matching **no presentation, remote attendees, training, small group, and no breakout groups**, set `a` and `e` **on** and `x` **off**. The targets for `b`, `d`, and any other catalog devices remain unknown.

- **`a` on:** In R02, `a` started on. The first successful switch to off earned 0. If off had been the target, that change would have earned 1. Leave `a` on for this booking.
- **`e` on, `x` off:** In R02, turning `e` on and `x` off each earned 1, confirming both corrections.
- **Other devices unresolved:** R02 submitted `[b, d, e]` and failed. Missing `a` is a confirmed error, but the failure does not show it was the only one. `b` and `d` were left on without testing whether they belonged on; unlisted devices were not tested either.

R02 rules out **never on** for `a` and `e`, and **always on** for `x`. It does not distinguish the opposite constant rules from conditional rules that agree on this booking. For example, `a` or `e` could be always on, on for training, or on for remote attendees; `x` could be never on or on for presentations. Evaluate each device separately and use additional evidence for other bookings or unresolved switches. Change only switches that differ from the established target, check the updated on-list after each change, and reserve one call for `ready`.
</trajectory_skill>

<trajectory_skill id="R03">
## Provisional skill: Room setup for R03-like bookings

For a small training session with remote attendees and breakout groups but no presentation, **turn `a`, `b`, `d`, and `e` on and `y` off**. The record does not establish a complete target on-list.

- **`a`, `b`, `d` on; `y` off:** In R03, turning each of `a`, `b`, and `d` on and turning `y` off earned reward 1, confirming those targets.
- **`e` on, not off:** `e` started on. Its first action was a successful flip to off, but it earned 0. If off were the target, that flip would have earned 1. Keep `e` on if it already is.
- **`f` and any other catalog devices are unresolved:** `f` started on and was never changed. R03 submitted `[a,b,d,f]` and failed. The missing `e` is enough to explain that failure; it does not tell us whether `f` or any other switch was also wrong. `ready` returning `ok: true` confirms submission, not correctness.

Apply these findings only to the recorded booking attributes. For example, `e` being always on and `e` following `remote_attendees` both fit R03; `y` being never on and `y` following `presentation` both fit. Use additional evidence to distinguish these rules and resolve unknown switches. In a live setup, change only mismatches, check the updated on-list after each call, and reserve one call for `ready`.
</trajectory_skill>

<trajectory_skill id="R04">
# Room setup: use the verified target for matching bookings

For a **large, in-person training session with breakout groups and no presentation**, the exact target on-list is **`a`, `b`, `e`**. Every other cataloged device must be off.

- **R04, steps 1–4:** Turning `a` and `b` on and `f` and `y` off each earned reward `1`, confirming those four corrections. `e` started on and was left unchanged.
- **R04, step 5:** `ready` returned `["a","b","e"]` with `task_success: true`. This confirms that `e` belonged on and every omitted device belonged off. The submission’s reward `0` is expected and does not contradict success.

**Scope:** R04 rules out “always off” for `a`, `b`, and `e`, and “always on” for every omitted device. It does not establish the converse. For example, `a` could be always on or follow `training`; `f` could be always off or follow `presentation`. Keep any rule using at most two booking attributes that agrees with the evidence for that device. A different booking is untested, not a reason to reuse this on-list automatically.

**Execution:** For a matching booking, change only switches that differ from the target, one at a time, and check each updated on-list. Reserve one call for `ready`; submit immediately if the room already matches.
</trajectory_skill>

<trajectory_skill id="R05">
## Room setup — provisional skill from R05

For a booking with **no presentation, remote attendees, no training, a large group, and breakout groups**, the exact target on-list is **`a`, `b`, `d`, `e`, `f`**. Leave every other catalog device off, including `c`. This target applies regardless of the starting switch states.

**Evidence:** R05 started with `a`, `b`, and `c` on. Turning `c` off and turning `d`, `e`, and `f` on each earned reward `1`, confirming those four corrections. `ready()` earned `0`, but `task_success: true` confirms the entire final on-list, including `a` and `b`, which were never touched.

**Limits:** Evaluate each device independently. For `a`, `b`, `d`, `e`, and `f`, R05 rules out “never on,” but “always on,” “on when remote attendees join,” and “on when the group is large and uses breakouts” all fit. For `c`, R05 rules out “always on,” but “never on” and “on when a presentation or training is planned” both fit. No different booking is resolved by this record alone.

**Apply:** Compare the target with the current complete on-list. Change only mismatches, one at a time, and verify each updated list. Reserve one of the 12 calls for `ready()`; call it immediately if the starting list already matches.
</trajectory_skill>

<trajectory_skill id="R06">
## Provisional skill: Infer room settings from recorded feedback

For bookings with a presentation, no remote attendees, no training, a large group, and breakout groups, **turn `a` and `e` on and keep `x` off**, regardless of their starting states.

- **`a` and `e` on:** In R06 steps 1–2, both started off and earned reward `1` when first switched on. This confirms their targets and rules out “never on” for either.
- **`x` off:** In R06 step 3, `x` started off, and its first successful switch to on earned `0`. If on were the target, that change would have earned `1`. This rules out “always on” for `x`.
- **`b` and `c` unresolved:** Both started on and were never tested. R06 submitted `[a,b,c,e,x]` and failed. The `x` mismatch alone explains the failure, but there may have been others. The `ready` status confirms submission, not correctness.

For other bookings, evaluate each device separately. R06 does not distinguish “always on” from “on for presentations” for `a` or `e`, or “never on” from “on for remote attendees” for `x`. Keep any rule using at most two attributes that fits the evidence. Use successful final on-lists to resolve unknowns; once the target is known, change only mismatches, verify each updated list, and reserve one call for `ready`.
</trajectory_skill>

<trajectory_skill id="R07">
# Room setup — provisional skill from R07

For a large meeting with breakout groups and **no presentation, remote attendees, or training**, the evidence establishes that `a` and `b` should be **on** and `d`, `f`, and `y` should be **off**.

- In R07, turning `a` and `b` on and turning `d` and `f` off each earned `reward: 1`, confirming those target states despite the failed submission.
- `y` started off. Its first successful switch to on earned `reward: 0`. Because that switch would have earned 1 if on were the target, `y` was a confirmed error in the submitted on-list `[a,b,e,y]`. A zero on a repeat or no-op would not establish the same thing.
- `e` started on and was never tested. `[a,b,e]` could be the exact target, but R07 does not establish that: `e` might need to be off, or another catalog device might need to be on. The failure cannot distinguish those possibilities because `y` was already wrong.

Treat these as booking-specific findings, not universal rules. R07 rules out “never on” for `a` and `b` and “always on” for `d`, `f`, and `y`; the opposite constants and compatible rules using one or two booking attributes remain possible. Use additional evidence to resolve unknowns, change only mismatched switches, verify the updated on-list after each change, and reserve one call for `ready`.
</trajectory_skill>

<trajectory_skill id="R08">
## Room setup: match the booking before applying the recorded target

**Verified for this booking:** When there is no presentation, remote attendees are joining, the session is training, the group is large, and there are no breakout groups, the exact target is **`a`, `b`, `d`, and `e` on; every other catalog device off**. In **R08**, turning `a` and `b` on and `f` off each earned 1 point. The successful `ready` observation confirmed `[a, b, d, e]`, including `d` and `e`, which were already on and never touched.

**Do not generalize from one booking.** Evaluate each device separately. R08 rules out “never on” and “on exactly when a presentation is planned” for `a`, `b`, `d`, and `e`. It rules out “always on” and “on exactly when remote attendees are joining” for `f`. But “always on” and “on exactly when remote attendees are joining” both still fit each of `a`, `b`, `d`, and `e`; “never on” and “on exactly when breakout groups are planned” both still fit `f`. Other one- or two-attribute rules that give the same states in R08 remain possible.

**Apply the target, not the recorded actions.** For a matching booking, compare the current on-list with the target. Change only mismatched switches, one at a time, and verify the updated list after each call. Reserve one call for `ready`; call it immediately if the room already matches.
</trajectory_skill>

<trajectory_skill id="R09">
## Provisional skill: Set up the room for an R09 booking

When a booking has a presentation, no remote attendees, no training, a large group, and no breakouts, the exact target on-list is **`a`, `b`, `c`, `e`**. Every other catalog switch must be off.

**Evidence (R09):** Starting from `[b, d, x]`, turning `a`, `c`, and `e` on and `d` and `x` off each earned reward `1`, confirming those five corrections. `b` stayed on without being touched; the successful `ready` with `[a, b, c, e]` confirms that `b` was required too. The `ready` reward of `0` does not contradict success.

**Limits:** Evaluate rules separately for each device. R09 rules out “never on” for `a`, `b`, `c`, and `e`, and “always on” for `d` and `x`. It does not establish the opposite constants: for each on-device, always on, presentation only, and presentation **and** large group all fit; for each off-device, never on, remote attendees only, and training only all fit. These alternatives are untested on other bookings. A zero switch reward alone does not establish the target state.

**Apply:** For a matching booking, compare the current on-list with the target, change only mismatches one switch at a time, and verify the updated list after each call. Reserve one call for `ready`; submit immediately if the starting list already matches. For a different booking, use additional evidence rather than assuming the R09 target carries over.
</trajectory_skill>

<trajectory_skill id="R10">
## Provisional room-setup skill

For the booking in **R10**—no presentation, all attendees in person, training, small group, and breakouts—set **`a` on** and **`d` and `x` off**, regardless of their starting settings. R10 started with `[b,d,x]`; turning `a` on and turning `d` and `x` off each earned reward `1`, confirming all three targets.

**Do not copy R10’s final on-list `[a,b]`.** The `ready` call was accepted, but `task_success` was false. Since the three credited settings were still correct, **`b` needed to be off, another catalog device needed to be on, or both**. `b` was never changed, and the zero reward on `ready` does not resolve its target. If the catalog has no other devices, `b` must be off.

**For other bookings, keep the rules provisional.** R10 rules out “never on” for `a` and “always on” for `d` and `x`. It does not distinguish `a` being always on from an attribute-based rule, or `d` and `x` being never on from attribute-based rules. Evaluate each device separately using the available evidence and the two-attribute limit. Once the full target is known, change only mismatched switches, check the updated on-list after each change, and reserve one call for `ready`.
</trajectory_skill>

<trajectory_skill id="R11">
## Room setup from partial evidence

For the **R11 booking** (no presentation, remote attendees, no training, large meeting, no breakouts), the target has **`b`, `d`, `e` on** and **`f`, `y` off**. Each of those five changes earned reward 1, which confirms that the switch started wrong and was moved to its target state. The failed submission does not undo those confirmations.

R11 submitted with exactly `a`, `b`, `c`, `d`, and `e` on. `ready` was accepted, but `task_success` was false, so that exact on-list is ruled out for this booking. Neither `a` nor `c` was tested. If the seven observed IDs are the whole catalog, at least one of `a` and `c` must be off; either one alone or both could be off. If the catalog contains another device, a required but unlisted device could instead explain the failure.

Do not generalize R11 into an always or never rule. It rules out **never on** for `b`/`d`/`e` and **always on** for `f`/`y`, but the opposite constants and conditional rules that agree with R11 remain possible. For example, “on for remote attendees” and “on for large meetings” both fit the credited on-settings; R11 cannot distinguish them.

For future bookings, use successful final on-lists as exact targets for matching attributes. Evaluate each device separately against the evidence and the two-attribute limit. Once the target is known, change only mismatches, verify each updated on-list, and reserve one call for `ready`. If the room already matches, call `ready` immediately.
</trajectory_skill>

<trajectory_skill id="R12">
# Room setup — provisional skill

For a booking with a presentation and training, no remote attendees, a small group, and no breakouts, the exact target on-list is `["a","b","c","e"]`. Every other catalog device must be off. This target applies to the same booking attributes regardless of which switches start on.

**Evidence (R12):** Steps 1–2 earned 1 each for turning `b` and `e` on; steps 3–4 earned 1 each for turning `f` and `y` off. The successful `ready` confirmed the full on-list, including `a` and `c`, which were already on and needed no action.

**Limits:** Evaluate each device separately. R12 rules out “never on” for the four included devices and “always on” for every excluded device. For the included devices, “always on,” “on for presentations,” “on for training,” and “on only when both are true” are all still possible. For `f` and `y`, “never on,” “on for remote attendees,” and “on for large meetings” are still possible. These are examples, not established rules. For a different booking, retain all rules using at most two attributes that fit the evidence; if they disagree, the target is unresolved.

**Procedure:** Change only switches that differ from the established target, one at a time, and verify each updated on-list. Reserve one call for `ready`; call it immediately if the room already matches. In historical records, a reward of 1 confirms the credited setting, a zero alone does not identify a target, and a failed submission does not identify which switch was wrong.
</trajectory_skill>

<trajectory_skill id="R13">
## Provisional room-setup skill

**Use this exact target for the booking recorded in R13:** presentation planned, no remote attendees, training session, small group, and breakout groups. Turn on `a`, `b`, `c`, and `e`; leave every other catalog device off, including `d` and `y`.

**Evidence:** R13 started with `a`, `d`, and `y` on. Turning `b`, `c`, and `e` on and turning `d` and `y` off each earned reward 1, confirming those corrections. `a` stayed on. The final `ready()` call showed `[a, b, c, e]` and `task_success: true`, confirming the entire target list despite the submission’s reward of 0.

**Limits:** R13 rules out any candidate rule that gives a different setting for any device on this booking. It does not distinguish an always-on rule from a matching conditional rule for an on device, or a never-on rule from a matching conditional rule for an off device. For example, `b` could be always on or depend on presentation or training; `d` could be never on or required for a large group. One- and two-attribute rules that match R13 remain possible. No other booking combination is settled by this record alone.

**Apply:** Compare the current complete on-list with the supported target. Change only mismatches, one switch at a time, checking the updated list after each call. Reserve one call for `ready()`; submit immediately if the starting list already matches.
</trajectory_skill>

<trajectory_skill id="R14">
## Room setup: provisional skill from R14

For a **large, in-person training session with a presentation and no breakouts**, set `c` and `e` **on** and `d` and `y` **off**. In R14, each of those changes earned `reward: 1`, confirming its target state for that booking even though the episode failed.

**Do not treat `[a, c, e]` as the complete target.** R14 submitted that exact on-list and received `task_success: false`. All four credited settings were still correct at submission, so at least one untouched switch was wrong: `a` needed to be off, an unlisted catalog device needed to be on, or both. If `a`, `c`, `d`, `e`, and `y` are the entire catalog, the target is `[c, e]`; otherwise, R14 alone does not settle `a` or identify any missing device. The `ready` call’s zero reward does not identify the error.

**Do not generalize from one booking.** R14 rules out *never required* for `c` and `e` and *always required* for `d` and `y`. It does not distinguish the opposite constant rules from attribute-based rules that agree on this booking. Evaluate each switch separately using additional evidence.

Once the full target is known, change only mismatched switches, checking the updated on-list after each call. Reserve one call for `ready`; submit immediately if the starting list already matches.
</trajectory_skill>

<trajectory_skill id="R15">
## Provisional skill: Set up the room by booking attributes

For the **R15 booking**—no presentation, remote attendees, training, a large group, and breakout groups—the evidence establishes these targets:

- **On: `a`, `b`, `e`, `f`.** In R15 steps 1–3, turning on `a`, `b`, and `e` from off each earned 1. In step 4, `f` started on and its first valid change to off earned 0. If off had been its target, that change would have earned 1, so `f` must stay on.
- **Off: `x`.** In R15 step 5, turning `x` off from on earned 1.
- **Unresolved: `d` and any other catalog switches not tested.** `d` stayed on throughout. R15’s final on-list was `[a,b,d,e]` and `task_success` was false despite `ready()` returning `ok: true`. Leaving `f` off was enough to explain the failure; the record does not show whether restoring `f` alone would have been enough to succeed.

Apply these findings to the matching booking. For each switch, keep constant rules and rules using at most two attributes if they agree with the evidence. R15 rules out **never on** for `a`, `b`, `e`, and `f`, and **always on** for `x`; it does not distinguish the opposite constants from conditional rules that give the same settings here.

Once the full target is known, change only mismatched switches, one at a time, and verify the updated on-list. Reserve one call for `ready()`; submit immediately if the starting state already matches.
</trajectory_skill>

<trajectory_skill id="R16">
# Room setup: reuse the verified R16 target

- **Verified booking:** Presentation and remote attendance are both true; training, large meeting, and breakout groups are all false. For this exact combination, turn **on `a`, `b`, `c`, and `d`** and leave **every other catalog device off**, including `f` and `x`.
- **Evidence:** R16 started with `[d, f, x]`. Turning `a`, `b`, and `c` on and `f` and `x` off each earned `reward: 1`. `d` stayed on without a call. The successful `ready` ended with `[a, b, c, d]`, confirming the full target, including untouched devices. Its zero reward was expected.
- **What remains unresolved:** Evaluate rules per device. R16 rules out “never on” for `a`–`d`, “always on” for every other device, and any conditional rule that gives the opposite state for this booking. It does **not** establish which attributes matter. For an on device, “always on,” “on for presentations,” and “on only when both presentation and remote attendance are true” all fit. For an off device, “never on,” “on for training,” and “on for large meetings” all fit. Other booking combinations are untested.
- **How to apply:** For a matching booking, compare the current on-list with the verified target and change only mismatches, one switch at a time. Check the returned on-list after each call; `ok: false` means nothing changed. Reserve one of the 12 calls for `ready`, and call it immediately if the lists already match.
</trajectory_skill>

<trajectory_skill id="R17">
## Provisional skill: Set up the room by booking attributes

**Confirmed rule for the recorded booking:** When a presentation is planned, remote attendees are joining, there is no training, the group is large, and everyone stays together, the target on-list is exactly `a`, `b`, `c`, `d`, `e`. Apply this target regardless of which switches start on.

**Evidence (R17):** The room started with `c` and `e` on. Turning on `a`, `b`, and `d` earned reward `1` each, confirming those corrections. `ready()` succeeded with all five on, confirming that the untouched `c` and `e` were also required. No listed device should be off for this booking.

**What remains unresolved:** For each device independently, R17 rules out “never required” and any conditional rule that would turn it off for this booking. It does not distinguish “always required” from compatible one- or two-attribute rules, such as “on for presentations,” “on when there is no training,” or “on when the group is large and has remote attendees.” These alternatives agree on R17 and may disagree on other bookings; the devices need not share a rule.

**How to apply it:** For other bookings, use any additional evidence to narrow each device’s rule separately. Treat successful final on-lists as exact targets and reward `1` as confirmation of that individual correction, even in a failed episode. A zero reward or a failed submission alone does not identify a switch’s target. Once the target is known, change only mismatched switches, one at a time, and verify the updated on-list. Reserve one call for `ready()`; call it immediately if the starting list already matches.
</trajectory_skill>

<trajectory_skill id="R18">
# Provisional skill: Set up the room using R18

For a booking with a **presentation, remote attendees, a large group, and breakout groups, but no training**, the target includes `a`, `b`, and `f`, regardless of their starting states. In **R18, steps 1–3**, each started off and earned `reward: 1` when turned on. The failed submission does not undo those confirmations.

**Do not reuse R18’s full final on-list.** R18 submitted `[a,b,c,e,f]` and received `task_success: false`. Since `a`, `b`, and `f` were correct, at least one of `c` or `e` needed to be off, at least one catalog device absent from the list needed to be on, or both. Neither `c` nor `e` was tested individually. Both could be correct on only if another catalog device was missing. The `ready` call’s `ok: true` and zero reward do not identify the mismatch.

**Keep rules provisional.** For `a`, `b`, and `f`, “never required” is ruled out, but “always required” and conditional rules such as “when there is a presentation” or “when there is no training” all fit R18. Other booking combinations are untested. Evaluate each device separately under the two-attribute limit, while retaining the constraint that R18’s submitted list was not the full target.

When the full target is established, change only mismatched switches, verify each updated on-list, and reserve one call for `ready`. If the starting list already matches, call `ready` immediately.
</trajectory_skill>

<trajectory_skill id="R19">
## Provisional room setup skill

For bookings with **presentation, training, large meeting, and breakout groups all true, and remote attendees false**, R19 establishes that `a`, `c`, and `e` belong **on**, while `d`, `f`, and `y` belong **off**. Each of these six changes earned `reward: 1` and remained in effect at submission. The failed episode does not invalidate those corrections.

R19’s `ready()` call was accepted with `[a,b,c,e,x]` on, but `task_success` was false. Thus that exact setup is ruled out for this booking. If the eight observed IDs are the entire catalog, at least one of `b` and `x` must be off; either one alone or both could be off. Neither was tested individually. If the catalog has additional switches, a missing required switch is another possible explanation.

Apply these confirmed states only to matching bookings. R19 rules out “never on” for the three confirmed-on switches and “always on” for the three confirmed-off switches, but it establishes no constant rule or attribute dependency. For future setups, use the full catalog and any additional evidence to resolve unknowns, change only mismatched switches, verify each updated on-list, and reserve one call for `ready()`.
</trajectory_skill>

<trajectory_skill id="R20">
## Room setup: reuse verified targets for matching bookings

**Verified for R20:** When `presentation`, `remote_attendees`, `training`, and `breakout_groups` are true and `large_meeting` is false, the exact target on-list is **`a, b, c, d, e, f`**. Leave every other device off. This target applies to the same booking attributes even if the starting switches differ.

**Evidence:** In R20, turning on `a`, `c`, and `e` and turning off `x` and `y` each earned `reward: 1`, confirming those corrections. `b`, `d`, and `f` started on and were untouched; the successful `ready` with final on-list `a, b, c, d, e, f` confirms they were already correct.

**Limits:** Evaluate each device separately. R20 rules out “never on” and “on only for large meetings” for `a`–`f`, and rules out “always on” and “on whenever there is a presentation” for `x` and `y`. But it cannot distinguish, for example, “always on” from “on when presenting” for any of `a`–`f`, or “never on” from “on for large meetings” for `x` or `y`. For other bookings, retain all rules consistent with the evidence and treat a target as unresolved where they disagree.

**Workflow:** Compare the verified target with the current on-list, change only mismatches one at a time, and check the updated list after each call. Reserve one call for `ready`; submit immediately if the lists already match. A zero reward alone does not establish a target, and a failed submission does not identify which switch was wrong.
</trajectory_skill>