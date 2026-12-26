# Meeting Room Breakout Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce room setup policy for bookings with breakout groups, large meetings, presentations, remote attendees, and training sessions.

## Possible Strategies
1. Activate breakout group devices a and b using shared logic
2. Deactivate device x during training/presentation scenarios
3. Enable presentation and remote support devices c and d
4. Ensure training-specific devices e are on
5. Disable non-required devices f, x, y

## Retrieved Lessons
- breakout-groups-activate-a-b: Ensures devices a/b are on during breakout groups
- multi-select-mr10-r02: Deactivates device x during breakout groups in training/presentation scenarios
- multi-select-mr10-r11: Provisional setup for training with presentation and large meetings

## Execution Checklist
1. Confirm breakout_groups is true (current booking has it set)
2. Execute breakout-groups-activate-a-b to ensure devices a and b are on
3. If training and presentation are true, turn off device x
4. If presentation and remote_attendees are true, turn on devices c and d
5. If training is true, ensure device e is on
6. If f is present in on-list, turn it off
7. If y is present in on-list, turn it off
8. Verify final on-list matches: [a, b, c, d, e] with [x, y, f] off
9. Call ready() when all required devices are on and others are off

## Cautions
- Conflicting device state requirements may require prioritization based on current booking attributes
- Device y is not addressed in retrieved skills but should be turned off if not required
- Device f should be turned off if present in on-list
- Always verify final configuration matches policy requirements before calling ready()

Current observations and environment feedback always override this skill.