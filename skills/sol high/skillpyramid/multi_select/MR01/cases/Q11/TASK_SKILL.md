# Infer and Verify the MR01 Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog switches must be on or off for the current booking, reconcile that target with the live room state, and confirm readiness only after verifying a complete match.

## Possible Strategies
- **Exact profile match:** Compare all five booking attributes, not the initial on-list. A successful historical episode with the same profile gives the exact target: listed devices are on, and every other catalog device is off. Compare final on-lists when multiple attempts share a profile, even if they started differently.
- **Policy inference:** If no successful record matches exactly, evaluate each catalog device independently. Consider both constants and all Boolean truth tables over one or two booking attributes. Discard rules that contradict confirmed historical settings. A device’s current target is known if every surviving rule gives the same value for the current booking, even if the underlying rule is not unique. If rules disagree, seek more supplied evidence; if none survive, recheck the evidence and profile mapping.

## Retrieved Lessons
In the order **presentation, remote attendees, training, large meeting, breakout groups**, the supplied records establish:

- **R01** `(0,0,0,0,1)`: exact on-list `a, b`.
- **R09** `(1,0,0,1,0)`: exact on-list `a, b, c, e`.
- **R08** `(0,1,1,1,0)`: exact on-list `a, b, d, e`.
- **R17** `(1,1,0,1,0)`: exact on-list `a, b, c, d, e`.
- **R07** `(0,0,0,1,1)`: `a` and `b` on; `d`, `f`, and `y` off. The failed final on-list `a, b, e, y` does not settle `e`.
- **R14** `(1,0,1,1,0)`: `c` and `e` on; `d` and `y` off. The failed final on-list `a, c, e` rules out that complete configuration, not any particular unverified switch.

A historical reward of 1 confirms the setting applied, whether on or off, even if the episode later failed. A zero alone proves nothing. It is informative in R07 because the record shows that `y` started off and its first successful change to on earned zero. Had on been the target, that change would have earned 1.

## Execution Checklist
1. Read the five booking facts, full catalog, latest complete on-list, room status, and remaining call budget. In the supplied observation all five facts are true and `x` and `y` are currently on. None of the listed records is an exact profile match, and the starting on-list is not evidence of the target.
2. Build a target for every catalog device using exact-match evidence or agreement among surviving rules. Keep unresolved devices distinct from confirmed-off devices. A failed final rules out only the submitted configuration; it identifies a particular wrong switch only if independent evidence settles every other switch.
3. Compare the confirmed target with the latest complete on-list in both directions: required devices that are missing and extra devices that are on. The episode permits 12 calls, including rejected calls and readiness confirmation. Reserve one call for confirmation.
4. Because the supplied action space is empty, keep the plan at the state-check level. Where the live environment authorizes changes, reconcile one mismatch at a time while the episode is open. After each result, recheck the full on-list, status, and calls remaining. A rejection changes no switch.
5. Confirm readiness only when every catalog target is known and the live on-list exactly matches it. If the initial state already matches, proceed directly to confirmation. Verify that the environment accepted readiness; do not claim to have observed the hidden grade.

## Cautions
Do not transfer a target from a similar profile, infer policy from retrieval rank or peer links, or assume that making another booking attribute true can only add devices. Historical success confirms untouched switches as well as changed ones. Do not replay historical changes, use live calls to probe the policy, or submit a partial match: live step rewards are hidden.

Current observations and environment feedback always override this skill.