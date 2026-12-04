# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with remote attendees (`remote_attendees: true`) using policy-based device state evaluation.

## Possible Strategies
1. Evaluate required devices using booking attributes (`remote_attendees: true` in this case)
2. Toggle devices to target state one at a time
3. Confirm all non-required devices are off
4. Execute final `ready()` validation

## Retrieved Lessons
- **multi-select-mr10-r16** provides patterns for remote attendee support (devices c/d on, f/x off)
- **multi-select-mr10-r17** establishes remote_attendees → device d activation
- **multi-select-mr10-r06** confirms x should be off when remote_attendees is true

## Execution Checklist
1. Verify current observation: `remote_attendees: true`, devices `a` and `x` are on
2. Apply policy:
   - Turn on device **d** if not already on (from multi-select-mr10-r17)
   - Turn off device **x** if currently on (from multi-select-mr10-r16)
   - Leave device **a** on (assumed always-on for room base configuration)
3. Confirm all other devices are off
4. Call `ready()` when all required devices are on and non-required devices are off

## Cautions
- Device catalog details are not explicitly provided; decisions rely on attribute correlations
- Avoid assuming device functions beyond booking attribute patterns
- Verify each toggle operation sequentially to ensure compliance
- If `calls_left` reaches 0 before completion, the task will fail

Current observations and environment feedback always override this skill.