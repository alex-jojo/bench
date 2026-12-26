# Meeting Room Setup with Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups, presentation, and remote attendees by ensuring the correct devices are on or off based on the booking attributes.

## Possible Strategies
1. **Confirm Breakout Groups Requirement**: Ensure devices `a` and `b` are on (already on in this case).
2. **Handle Presentation and Remote Attendees**: 
   - Ensure devices `c` and `d` are on (already on).
   - Turn off device `f` if it is on (as per policy for presentation and remote attendees).
3. **Verify Final State**: Confirm all required devices are on, and others are off before calling `ready()`.

## Retrieved Lessons
- **Breakout Groups**: Devices `a` and `b` must be on when `breakout_groups` is true (already satisfied).
- **Presentation and Remote Attendees**: Devices `a`, `b`, `c`, and `d` must be on, while `f` and `x` must be off (based on historical success in R16).
- **Device Overrides**: Explicitly turn off `f` if it is on to align with the target state.

## Execution Checklist
- **Step 1**: Verify `breakout_groups` is true (already satisfied).
- **Step 2**: Confirm devices `a` and `b` are on (already on, no action needed).
- **Step 3**: Check if device `f` is on. If yes, call `set_device("f", false)`.
- **Step 4**: Confirm devices `c` and `d` are on (already on, no action needed).
- **Step 5**: Ensure all other devices (e.g., `e`, `x`) are off (no action needed if already off).
- **Step 6**: Call `ready()` when all required devices are on and others are off.

## Cautions
- **Device Conflicts**: If `f` is already off, no action is needed, but verify other devices are in the correct state.
- **Policy Compliance**: Ensure no additional devices are toggled unless explicitly required by attributes.
- **Call Limit**: Reserve one call for `ready()` to meet the completion requirement.

Current observations and environment feedback always override this skill.