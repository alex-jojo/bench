# Meeting Room Setup with Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room with breakout groups and remote attendees by adjusting device states according to fixed setup policies, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (breakout_groups=true, remote_attendees=true)
2. Apply breakout groups configuration rules from multi-select-mr08-r01
3. Verify remote attendees requirements from multi-select-mr08-r16
4. Sequentially adjust switches while tracking device states
5. Confirm readiness when all requirements met

## Retrieved Lessons
- **Breakout Groups Configuration (r01):** When breakout_groups is true, ensure devices a, b, and f are on; devices d and x must be off.
- **Remote Attendees (r16):** When remote_attendees is true, device x must be off (confirmed by trajectory R16).
- **Training with Remote (r10):** While training is false here, remote_attendees still require x to be off.

## Execution Checklist
1. **Verify Initial State:** Current on-list is [a, x]
2. **Turn Off x:** Required by breakout_groups (r01) and remote_attendees (r16)
3. **Turn On b:** Required by breakout_groups (r01)
4. **Turn On f:** Required by breakout_groups (r01)
5. **Confirm Final State:** All required devices (a, b, f) should be on; non-required devices (x, d, y) should be off
6. **Call ready()** when all device states match the target configuration

## Cautions
- Policy constraints may override initial device states
- Must verify all device requirements for breakout groups and remote attendees
- Action_space limitations require state-based decisions without direct device commands
- If any device starts in the correct state, no action is needed for it

Current observations and environment feedback always override this skill.