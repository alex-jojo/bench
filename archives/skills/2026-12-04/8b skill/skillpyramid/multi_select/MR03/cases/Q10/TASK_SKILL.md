# Room Setup by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes like breakout groups, presentations, and remote attendance while following a fixed setup policy.

## Possible Strategies
1. Evaluate device requirements against booking attributes
2. Verify current device states against target configuration
3. Activate required devices and deactivate others
4. Confirm room readiness with final check

## Retrieved Lessons
- Use booking attributes to determine device states
- Prioritize large_meeting over breakout_groups for conflicting rules
- Always-on devices (a, b) should remain active unless explicitly overridden

## Execution Checklist
- Check device 'e' state: Should be ON (breakout_groups is true)
- Verify device 'x' state: Should be OFF (remote_attendees is true)
- Confirm device 'y' state: Should be OFF (large_meeting is false)
- If any devices are in incorrect states, use set_device() to adjust
- After all adjustments, call ready() when all required devices are active and others are off

## Cautions
- Device 'd' requires breakout_groups=true and large_meeting=false (currently meets criteria)
- Device 'f' requires training=true or breakout_groups=true (currently meets criteria)
- Always verify device states after each adjustment
- Reserve one call to finish with ready()

Current observations and environment feedback always override this skill.