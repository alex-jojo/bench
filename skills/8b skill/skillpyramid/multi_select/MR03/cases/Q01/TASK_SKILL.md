# Room Setup by Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices using booking attributes and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes to determine required device states
2. Compare with initial device states (a, b, d, e are on)
3. Adjust switches sequentially using set_device tool
4. Call ready() when target state is achieved

## Retrieved Lessons
- Use booking attributes to determine device states as defined in device-configuration-by-attributes
- Always-on devices like 'a' and 'b' remain unchanged
- Devices 'd' and 'e' require specific attribute conditions to be met
- Devices 'x' and 'y' depend on remote participation and meeting size

## Execution Checklist
- Check if device 'd' is on (should be off since breakout_groups and large_meeting are false)
- Check if device 'e' is on (should be off since breakout_groups and large_meeting are false)
- Check if device 'x' is off (should be on since remote_attendees and large_meeting are false)
- Check if device 'y' is off (should be on since remote_attendees and large_meeting are false)
- If any device is in incorrect state, use set_device to adjust
- After all adjustments, call ready()

## Cautions
- Default device states may vary between rooms
- Initial observation may already match target state
- Policy rules for device requirements are not explicitly defined in the context
- Ensure only one device is adjusted per tool call
Current observations and environment feedback always override this skill.