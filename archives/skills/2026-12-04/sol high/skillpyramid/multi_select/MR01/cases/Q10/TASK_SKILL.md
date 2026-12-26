# Infer and Verify a Meeting-Room Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog devices must be on and which must be off for the current booking. Keep the inferred target separate from the live room state.

## Possible Strategies
- **Exact profile match:** Compare all five booking attributes. A successful episode for the same venue and profile gives the complete target: every listed device is on, and every omitted catalog device is off. Compare final on-lists, not starting states or action sequences.
- **Policy inference:** If no successful episode matches, collect reliable historical on/off labels for each device separately. Retain every constant rule and every Boolean truth table over one or two booking attributes that fits those labels. Evaluate the surviving rules on the current profile. A device is resolved if all surviving rules agree on its current value; the full rule need not be uniquely identified. If rules disagree, seek more evidence. If no rule survives, recheck the venue, profile, catalog IDs, and evidence before proceeding.

## Retrieved Lessons
- `multi-select-mr01-r01`, `multi-select-mr01-r08`, `multi-select-mr01-r09`, `multi-select-mr01-r17`, and `multi-select-mr01-r05` show why a successful final on-list is stronger than a list of rewarded changes: it confirms untouched devices too. None of these profiles exactly matches the current booking.
- `multi-select-mr01-r07` shows how to use partial evidence from a failed episode. A reward of 1 confirms the value set, including off. A zero can establish the starting value only when the trace verifies the first successful departure from that value: if the opposite value were the target, this transition would have earned 1. A zero on a no-op, repeat, or rejected change does not support that inference.
- The current MR01 booking has a presentation, remote attendees, and breakouts, with no training and a small group. The records resolve `f` as on: R07 and R05 differ only in remote attendance and disagree on `f`, so its rule must use remote attendance. Compared with R05, R08 differs in training and breakouts, while R17 differs in presentation and breakouts; both disagree with R05 on `f`. With only one additional attribute allowed, that attribute must be breakouts. The current booking matches R05 on both, so `f` is required and is already on. This does not establish the complete target.

## Execution Checklist
1. Record the five booking values, the device catalog, the latest complete on-list, the episode status, and the remaining call count. Treat an unknown attribute as unknown, not false.
2. Resolve every catalog device from an exact successful match or agreement among surviving rules. Keep unresolved devices separate; do not treat their starting states as evidence.
3. Once the target is complete, compare it with the latest on-list as sets. Count both missing required devices and extra devices. Plan one change per mismatch and reserve one of the 12 calls for readiness confirmation.
4. When switch operations are available, address one mismatch at a time while the episode is open and check the complete returned on-list after each change. A rejection leaves the state unchanged but consumes a call; recompute the remaining mismatches and budget from the latest feedback.
5. Confirm readiness only when the complete on-list exactly matches the supported target. If it already matches at the start, no switch changes are needed. Verify the resulting readiness status without claiming the hidden grade.

## Cautions
A failed submission alone does not identify any wrong switch. Keep historical traces separate, and do not transfer a full target across profiles that differ on even one attribute. Live rewards are hidden, so switch changes are not correctness probes. The supplied action space is empty; this skill provides planning and verification criteria, not executable commands.

Current observations and environment feedback always override this skill.