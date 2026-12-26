# Infer and Verify the Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog switches must be on or off under the venue’s fixed booking policy. Verify the complete live state before confirming readiness.

## Possible Strategies
1. **Look for a successful exact match first.** Compare the venue and all five booking attributes: presentation, remote attendees, training, large meeting, and breakout groups. A success with the same profile supplies the complete target, including untouched switches. Compare final on-lists as sets across matching successes, regardless of their starting states. If they disagree, recheck the records rather than choosing one by majority.
2. **Infer each device’s target independently when no exact match exists.** For each catalog device, label its state in every successful record: present in the final on-list means on; absent means off. Add any states confirmed by historical switch feedback. Consider both constant rules and all Boolean truth tables over one or two booking attributes. For each choice of attributes, project the labeled records onto those attributes. Discard the choice if identical projected values have conflicting labels; otherwise retain all assignments to unobserved truth-table entries.
3. **Check agreement on the live profile.** A device’s target is confirmed if every surviving rule predicts the same value for the current booking. The rule itself need not be unique. If predictions disagree, mark that device unresolved and look for additional evidence. If no rule survives, recheck the evidence, profile encoding, and venue before proceeding.

## Retrieved Lessons
- R01, R09, R08, R17, and R05 show why the complete final on-list matters more than the historical action sequence. A switch can be required without ever having been changed. R17’s on-list is specific to its profile, not a venue-wide default.
- R07 shows how to extract partial evidence from a failed attempt. A reward of 1 confirms the state set by that switch change, whether on or off. A zero can be informative only with sufficient history: if the first successful change away from the known starting value earned zero and no earlier credit was possible, the starting value was the target. That is why R07 confirmed `y` off, while the failed submission did not resolve untouched `e`.
- None of the supplied successful profiles exactly matches the small, remote-only MR01 booking. For example, both “`a` is always on” and “`a` is on when the group is large or uses breakouts” fit the supplied evidence but disagree on this booking. Seeing `a` already on does not resolve that disagreement.

## Execution Checklist
1. Read the venue, five booking facts, catalog, complete current on-list, and remaining call count. Check episode status when provided. Use the booking facts, not keyword overlap or the starting switch state, to match records.
2. Build the target on-list only after resolving every catalog switch. Check both directions: which required devices are missing, and which currently on devices must be off?
3. Reserve one of the 12 calls for readiness confirmation. If the initial on-list already equals the complete target, confirm immediately without changing a switch. Otherwise, correct only mismatches, one switch at a time, and use each returned complete on-list to verify the change and recompute what remains. After a rejection, assume no switch changed, check the error, and account for the spent call. Continue only while the episode is open and the budget permits.
4. Confirm readiness only when the latest full on-list equals the established target. Check whether the confirmation was accepted; an accepted confirmation does not reveal the hidden grade. The supplied action space is empty, so these steps specify state checks and decision criteria, not executable command syntax.

## Cautions
Do not copy a nearby profile’s target, infer a device’s behavior from its name, or use a failed result or zero reward alone as a device label. Live observations hide step rewards, so toggling a switch cannot establish its target. If any catalog switch remains unresolved, do not claim the room is ready.

Current observations and environment feedback always override this skill.