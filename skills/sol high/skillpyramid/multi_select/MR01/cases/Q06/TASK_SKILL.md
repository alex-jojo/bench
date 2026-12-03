# Infer and Verify a Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on or off under the venue’s fixed policy, then verify the room against that target within the call budget.

## Possible Strategies
Use a successful historical final on-list directly when the venue and all five booking attributes match. Different starting states do not affect the target. If there is no exact successful match, infer each device’s target independently:

- Convert successful final on-lists into on/off evidence for every device in the applicable catalog, including untouched devices. Extract individual settings from failed episodes only when the switch evidence supports them.
- Consider both constants and all Boolean truth tables over any one or two booking attributes. Discard rules that contradict reliable evidence for that device.
- Evaluate the surviving rules on the current booking. If all agree, the device’s target is resolved even if its rule is not unique. Disagreement means the setting is unresolved; no surviving rule means the evidence or its interpretation needs review.

## Retrieved Lessons
- R01, R09, R08, R17, and R05 show that successful final on-lists are complete targets for their own profiles, not scripts or defaults. Here, R01 differs in remote attendance and R05 differs in group size. Neither is an exact match, even though each differs in only one attribute.
- R07 shows how to use partial evidence. A historical reward of 1 confirms the state set by that switch change, whether on or off, even if the episode later failed. A zero is informative only with sufficient action history: if it accompanied the first successful actual change away from the starting state, that change would have earned 1 had the new state been the target. A zero on a repeat, no-op, or rejected call does not establish a target.
- For this small remote breakout booking with no presentation or training, the records can resolve some settings without resolving the whole room. For example, if `f` is in the applicable catalog, R05 has it on and R07 confirms it off; those profiles differ only in remote attendance, so its rule must depend on that attribute. If `f` were off for the current booking, the rule would also have to depend on group size, the only difference from R05. But R05 and R08 agree on both remote attendance and group size while `f` differs. Therefore `f` must be on here. By contrast, both “remote attendees” and “remote attendees and a large group” fit the supplied evidence for `d`, but disagree here.

## Execution Checklist
1. Read the venue, device catalog, all five booking attributes, complete current on-list, episode status, and calls remaining. Treat the starting on-list as state, not as a policy hint.
2. Compare records by booking profile, not by starting state. Establish the desired state of every catalog device and track unresolved settings explicitly. Do not treat a partial target as complete.
3. Compare the complete target on-list with the latest observed on-list. Plan changes in both directions: missing required devices must be turned on, and extra devices must be turned off. Check that the remaining budget covers the mismatches plus one readiness confirmation.
4. If the live action space permits changes, correct one mismatch at a time while the episode is open. Read the complete updated on-list and remaining budget after each attempt. A rejection leaves the state unchanged but consumes a call.
5. Confirm readiness only when the open episode’s on-list exactly equals the complete supported target. If it already matches at the start, confirm immediately without changing any switches.

## Cautions
Do not infer targets from retrieval rank, device labels, the current on-list, or a failed result alone. Live observations hide step rewards, so switch changes cannot probe the policy. If the catalog, evidence, or available actions are insufficient, leave the affected settings unresolved rather than claiming readiness. The supplied action space is empty, so this checklist specifies decisions and checks rather than executable commands.

Current observations and environment feedback always override this skill.