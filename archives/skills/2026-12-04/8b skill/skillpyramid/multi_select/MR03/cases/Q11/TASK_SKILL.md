# Meeting Room Setup by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (training, breakout groups, large meeting, remote attendees, presentation) using a fixed setup policy.

## Possible Strategies
1. Evaluate all booking attributes to determine required device states
2. Adjust switches one at a time using set_device tool
3. Confirm final state with ready() call

## Retrieved Lessons
- Device 'a' is always on for large meetings and presentations
- Device 'b' is always on for training, breakout groups, and large meetings
- Device 'c' is on for presentation or training
- Device 'd' is on only if breakout groups are true and large meeting is false
- Device 'e' is on for breakout groups or large meetings
- Device 'f' is on for training or breakout groups
- Devices 'x' and 'y' are off when remote attendees or large meeting is true (with large meeting overriding remote attendees for 'y')

## Execution Checklist
- Check if 'a' is on (required for large meeting/presentation)
- Check if 'b' is on (required for training/breakout/large meeting)
- Check if 'c' is on (presentation or training)
- Check if 'd' is off (large meeting is true)
- Check if 'e' is on (breakout groups or large meeting)
- Check if 'f' is on (training or breakout groups)
- Check if 'x' is off (remote attendees or large meeting)
- Check if 'y' is off (large meeting overrides remote attendees)
- Call ready() when all required devices are properly configured

## Cautions
- Large meeting attribute overrides remote attendees for device 'y'
- Always-on devices (a, b) should not be turned off unless explicitly required
- Conflicts between attributes must follow priority rules in the policy
- Initial device states (x, y) must be validated against target configuration

Current observations and environment feedback always override this skill.