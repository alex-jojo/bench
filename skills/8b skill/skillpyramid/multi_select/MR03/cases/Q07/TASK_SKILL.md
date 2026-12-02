# Setup Room by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes when a training session is planned, ensuring all required devices are on and others are off.

## Possible Strategies
1. Verify training attribute is active
2. Identify devices required for training sessions using attribute-based rules
3. Compare current device states with target configuration
4. Adjust switches one at a time using set_device
5. Confirm readiness using ready() when all requirements are met

## Retrieved Lessons
- Device 'b' must be on for training sessions
- Device 'e' should be off when training is true and breakout_groups/large_meeting are false
- Device 'x' should be on when neither remote_attendees nor large_meeting are true

## Execution Checklist
- Check if training is true (current profile: training=true)
- Verify device 'b' is on (currently off)
- Turn off device 'e' (currently on)
- Turn on device 'x' (currently off)
- Confirm all required devices are on and others are off
- Call ready() when configuration is complete

## Cautions
- Ensure no device is left in an incorrect state
- Reserve one call to finish with ready()
- Follow priority rules: large_meeting overrides remote_attendees for device 'y'
Current observations and environment feedback always override this skill.