# Setup Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with remote attendees, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. **Identify Required Devices**: For remote_attendees = true, ensure device 'y' is off (per device-setup-for-training-and-breakout-groups). 
2. **Check Initial State**: Confirm devices 'a' and 'x' are already on (from initial observation). 
3. **Adjust Switches**: Turn off device 'y' if it is on. 
4. **Confirm Readiness**: Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Device 'y' must be off** for remote_attendees = true (from device-setup-for-training-and-breakout-groups). 
- **Devices 'a' and 'x' are already on** in the initial state and do not require changes. 
- **No other devices** are required for this configuration (training = false, large_meeting = false, breakout_groups = false). 

## Execution Checklist
- **Check device 'y' state**: If 'y' is on, call `set_device('y', false)`. 
- **Verify device states**: Ensure 'a' and 'x' remain on (no action needed). 
- **Call ready()**: Once all adjustments are made, call `ready()` to confirm the room is ready. 

## Cautions
- **Avoid changing devices** not explicitly required by the policy (e.g., 'd', 'f', 'x' are not required here). 
- **Do not override correct initial states** (e.g., 'a' and 'x' are already on). 
- **Reserve one call** for the final `ready()` action. 

Current observations and environment feedback always override this skill.