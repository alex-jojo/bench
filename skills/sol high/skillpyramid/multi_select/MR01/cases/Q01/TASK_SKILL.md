# Infer and Verify the Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices should be on or off for the current booking. Confirm readiness only when the complete observed on-list matches the verified target.

## Possible Strategies
First look for a successful episode at the same venue with all five booking flags identical. Its final on-list is the exact target, regardless of how the room started. If there is no exact match, combine evidence from the venue’s records and infer each device’s target independently.

For each device, consider both constant rules and all Boolean rules on one or two booking flags. To cover two-flag rules, consider every assignment of on or off to the four input combinations for each pair of flags. Discard rules that disagree with any verified historical setting. A device’s current target is established if every surviving rule predicts the same state for this booking; the underlying rule itself need not be unique. If predictions disagree, the target is unresolved. If no rule survives, recheck the evidence and profile encoding before proceeding.

## Retrieved Lessons
- R08 and R09 show why all five flags must match before transferring a target. The current starting on-list happens to equal the successful R08 final on-list, but R08 had remote attendees, training, and a large group.
- R01 describes a small meeting **with** breakouts, not an all-false booking. R17 and R05 show that a successful final on-list confirms untouched switches as well as corrected ones. Every catalog device omitted from that list is confirmed off.
- R07 shows how to extract partial evidence from a failed episode. A historical reward of `1` verifies the setting applied to that switch, whether on or off. A reward of `0` can rule out the applied setting only if the trace proves that setting would necessarily have earned `1` if correct. In R07, `y` started off and its first successful change to on earned `0`, so `y` belonged off. The failed submission did not establish the target for untouched `e`.

## Execution Checklist
1. Read the venue, device catalog, complete current on-list, episode status, and remaining call budget. Normalize the booking into `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`. Keep an unknown flag distinct from a confirmed false flag.
2. Compare final on-lists across records with identical booking flags, even when their starting lists differ. Use successful final lists as complete evidence; use failed records only for individual settings established by their switch histories.
3. Resolve each catalog device for the current profile. For the supplied all-false MR01 booking, the six retrieved records force `d` and `f` off, but allow both states for `a`, `b`, `c`, `e`, `x`, and `y`. The current on-list therefore shows a confirmed mismatch for `d`, but does not establish a complete target. Look for additional venue evidence before deciding unresolved settings or confirming readiness.
4. Compare confirmed settings with the latest on-list. Address only confirmed mismatches, one switch at a time, and reread the complete list after each result. Use the live remaining-call count, reserve one call for readiness, and act only while the episode is open. A rejection consumes a call without changing a switch.
5. Once every catalog setting is resolved, check that the latest on-list has no missing required devices and no extra devices. If it already matched initially, confirm readiness immediately without changing switches. Otherwise confirm only after the full match. Use the returned status to verify that the confirmation was accepted, not as evidence of the hidden grade.

## Cautions
Do not infer targets from starting states, profile IDs, retrieval scores, device names, or a failed outcome alone. A zero on a repeated setting, rejected attempt, or readiness confirmation does not identify a target. Live rewards are hidden, so speculative changes cannot test the policy. If evidence or budget is insufficient, do not present a partial match as a verified setup.

Current observations and environment feedback always override this skill.