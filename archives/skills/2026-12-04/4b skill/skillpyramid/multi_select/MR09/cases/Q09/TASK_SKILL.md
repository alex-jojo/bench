# Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large training session with required devices based on booking attributes (training: true, large_meeting: true, breakout_groups: false) and initial device states.

## Possible Strategies
1. Identify devices required by training and large_meeting attributes.
2. Adjust switches to match target states (on/off).
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **Training (true)** and **large_meeting (true)** require devices **a**, **b**, **c**, and **d** to be on (based on multi-select-mr09-r15 and r03).
- **Breakout_groups (false)** and **remote_attendees (false)** mean devices **e**, **f**, **y** should be off (based on r15 and r03).
- **Device c** is already on, so no action is needed (initial state matches target).

## Execution Checklist
1. **Check device states**: 
   - **a**: Turn on if off (required by training and large_meeting).
   - **b**: Turn on if off (required by training and breakout_groups).
   - **d**: Turn on if off (required by training and large_meeting).
   - **e**, **f**, **y**: Turn off if on (not required by current attributes).
2. **Adjust switches**:
   - Use `set_device(device, on)` to toggle devices as needed.
3. **Confirm readiness**:
   - Call `ready()` once all required devices are on and others are off.

## Cautions
- Ensure no devices are left on that aren’t required by the booking attributes.
- Verify initial states match target states before calling `ready()`.
- If a device is already in the correct state, avoid redundant toggles to conserve calls.

Current observations and environment feedback always override this skill.