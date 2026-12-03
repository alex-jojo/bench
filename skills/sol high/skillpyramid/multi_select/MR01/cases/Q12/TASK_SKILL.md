# Infer and Verify Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on and which must be off for the current booking. Confirm readiness only when the complete live on-list matches the established target.

## Possible Strategies
- **Exact profile match:** Match the venue and all five booking attributes: presentation, remote attendees, training, large meeting, and breakout groups. A successful episode’s final on-list establishes the exact target for that profile, regardless of how the switches started. Compare successful final lists for duplicate profiles; if they conflict, check the venue, attribute mapping, and records before proceeding.
- **Per-device inference:** If no successful exact match is available, build constraints for each device from the historical evidence. Test constant rules, one-attribute rules, and all two-attribute Boolean truth tables. Both true and false attribute values can matter; do not restrict the search to positive conditions or simple AND and OR rules. Discard rules that contradict confirmed settings. A device’s current target is established if every surviving rule predicts the same value for the current booking. If rules disagree, the device remains unresolved; if no rule survives, recheck the evidence.

## Retrieved Lessons
- `multi-select-mr01-r01`, `multi-select-mr01-r09`, `multi-select-mr01-r08`, `multi-select-mr01-r17`, and `multi-select-mr01-r05` show why the **successful final list**, not the switches touched, is the target. It confirms devices that started correct and never moved, as well as every omitted device’s off state. Even a profile that requires all its devices on does not establish any venue-wide constant.
- `multi-select-mr01-r07` shows how to use a failed episode without treating its final list as correct. A reward of 1 confirms the state set for that device, in either direction. A zero confirms the opposite of the requested state only when the trace shows a successful first change away from the initial state and a correction would necessarily have earned credit. In R07, that established `y` as off; it did not establish a target for untouched `e`. The failed outcome itself rules out only the complete submitted configuration.

## Execution Checklist
1. Read the current venue, all five booking values, the device catalog, the latest complete on-list, and any reported status and remaining calls. Keep the live state separate from policy evidence. The organizer’s description determines whether the group is large; the number of switches already on tells you nothing about the booking.
2. Establish a target bit for every catalog device. For the supplied MR01 remote-only profile, none of the retrieved successes is an exact match. The records do establish `f` as off: R05 and R07 differ only in remote attendance and establish opposite settings for `f`, so remote attendance is a required input. R08 and R17 each differ from R05 in breakouts and a different additional attribute, yet both confirm `f` off. With at most two inputs, breakouts must be the other input. The current booking agrees with R08 on both inputs. The remaining device targets are not uniquely determined by the supplied summaries.
3. Once the complete target is known, compare it with the live on-list in both directions: missing required devices must be turned on, and extra devices must be turned off. If there are no differences, confirm readiness immediately. Otherwise, check that there are enough calls for the mismatches plus one for readiness. The supplied action space is empty, so use only operations the execution environment makes available.
4. While the episode is open, correct one mismatch at a time and read back the complete updated on-list. After a rejection, treat the state as unchanged, check the error and remaining budget, and avoid repeating the same invalid request. Reserve one call for readiness.
5. Confirm readiness only after verifying exact set equality. Check that the environment reports the room as ready before describing the confirmation as accepted.

## Cautions
Do not copy the nearest historical profile, assume an unresolved switch should remain as found, or interpret an ordinary zero reward as an off signal. Seek additional evidence if any target remains unresolved; do not submit a partially verified room. Live rewards and the final grade are hidden, so do not use switch changes or readiness submission to probe the policy. Rejected and redundant calls still consume the episode’s limited budget.

Current observations and environment feedback always override this skill.