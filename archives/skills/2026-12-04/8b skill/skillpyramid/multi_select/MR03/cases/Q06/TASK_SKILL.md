# Configure Meeting Room by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes like breakout groups and remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (breakout_groups, remote_attendees)
2. Apply device configuration rules from the policy
3. Compare with current on-list (devices a/x)
4. Activate required devices not already on
5. Deactivate non-essential devices that are on
6. Confirm room readiness with ready() call

## Retrieved Lessons
- Device 'a' is always on and remains on regardless of attributes.
- Device 'x' must be turned off when remote_attendees is true.
- Additional devices (b, d, e, f) should be activated based on breakout_groups and other attributes.

## Execution Checklist
- Check if device 'x' is on: if yes, set_device('x', false)
- Check if device 'b' is on: if no, set_device('b', true)
- Check if device 'd' is on: if no, set_device('d', true)
- Check if device 'e' is on: if no, set_device('e', true)
- Check if device 'f' is on: if no, set_device('f', true)
- Call ready() after all required devices are configured

## Cautions
- Ensure no more than 12 calls are used (5 for device changes + 1 for ready())
- Verify device 'x' is off for remote attendees
- Confirm all required devices are on before finalizing
Current observations and environment feedback always override this skill.