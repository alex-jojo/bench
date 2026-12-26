# Infer and Verify a Meeting-Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog switches should be on for the current booking, then confirm readiness only when the complete observed on-list matches that target.

## Possible Strategies
- **Use a verified exact match first.** Match the venue and all five booking attributes, including those that are false. A successful historical final on-list gives the complete target for that profile: listed devices belong on and every other catalog device belongs off. Starting settings do not affect the target.
- **Otherwise, infer each switch independently.** Consider constant policies and every Boolean truth table over each pair of the five attributes. The pair tables also cover single-attribute policies by ignoring one input. Discard any policy that disagrees with a confirmed historical label for that switch. A setting is confirmed for the current booking only if at least one policy survives and all surviving policies give the same answer there. The policy itself need not be uniquely identified.

## Retrieved Lessons
The successful MR01 references establish the following exact targets for their own profiles. Attribute bits are ordered as `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.

- R08 `01110`: `a, b, d, e`
- R09 `10010`: `a, b, c, e`
- R17 `11010`: `a, b, c, d, e`
- R01 `00001`: `a, b`
- R05 `01011`: `a, b, d, e, f`

These are complete final states, not action sequences. They include required switches that started on and were never touched. Compare final on-lists for attempts with the same profile even when their starting states differ.

R07 `00011` failed, but credited corrections establish `a` and `b` on and `d` and `f` off. The transcript also establishes `y` off: it started off, and its first successful change to on earned zero. That change would have earned a point if on were the target. This inference requires a known starting state, a genuine successful change away from it, and no earlier credit for that switch in the episode. The failure itself supplies no further per-switch labels.

For the supplied presentation-only profile `10000`, none of these records is an exact match. Filtering the policies with these labels confirms `d` and `f` off, but does not resolve `a`, `b`, `c`, `e`, `x`, or `y` where present in the catalog. The starting list `a, b, d, e` is not evidence of the target.

## Execution Checklist
1. Read the venue, catalog, all five booking attributes, and the latest complete on-list separately. Check the episode status and remaining call count before making any change.
2. Establish a target for every catalog device using the exact-match or policy-filtering strategy. If no rule survives for a device, recheck the venue, profile, and historical evidence. If surviving rules disagree on the current booking, seek additional reference evidence and keep that setting unresolved.
3. Compare the confirmed targets with the latest on-list. A required device missing from the list needs to be turned on; a device listed but required off needs to be turned off. Correct only confirmed mismatches, one at a time. Use each returned on-list as the new state and recheck the status and budget. A rejected change leaves the room unchanged but still consumes a call.
4. Reserve one call for readiness confirmation within the 12-call limit. Confirm immediately if the starting list already equals the complete target. Otherwise, confirm only when the latest list exactly equals the complete target and the episode is still open. Do not confirm while any setting remains unresolved.

## Cautions
Do not choose a profile by keyword overlap, retrieval rank, or similar starting settings. A failed final establishes only that at least one setting was wrong. A historical reward of one confirms the state reached by that correction, whether on or off; zero alone does not identify a target. Live responses hide rewards, so do not spend calls probing. An accepted readiness confirmation does not reveal the hidden grade.

Current observations and environment feedback always override this skill.