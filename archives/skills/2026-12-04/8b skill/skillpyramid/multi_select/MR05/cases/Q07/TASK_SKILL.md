# Setup Training Room MR05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by adjusting device states according to the booking attributes and policy rules.

## Possible Strategies
1. **Check Booking Attributes**: Confirm `training = true` and other attributes (`presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`) are false.
2. **Identify Required Devices**: Use policy rules to determine which devices must be on/off. For training, ensure device `e` is on (already correct). 
3. **Adjust Devices**: Turn off devices `f` and `y` if they are on, as they are not required for training sessions.
4. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Skill: Room Setup for Training with Breakout Groups (multi-select-mr05-r02)**: Ensures device `e` is on for training sessions. Other devices (`c`, `f`, `y`) must be evaluated based on policy.
- **Skill: Provisional Room Setup Rule for Training and Remote Attendance with Breakout Groups (multi-select-mr05-r14)**: Indicates `f` and `y` should be off for training, even without breakout groups.
- **Skill: Large Meeting Breakout Group Configuration (multi-select-mr05-r11)**: Suggests turning off `f` and `y` for training, aligning with the observed need to deactivate non-essential devices.

## Execution Checklist
1. **Verify Initial State**: Devices `c`, `e`, `f`, `y` are on.
2. **Turn Off `f` and `y`**: Use `set_device("f", false)` and `set_device("y", false)` if they are on.
3. **Confirm Final State**: Ensure only required devices are on (`e`), and others are off.
4. **Call `ready()`**: Finalize setup when all adjustments are complete.

## Cautions
- **Unresolved Device States**: Devices `c` and `d` are not explicitly addressed in the policy. Assume they are correct unless further rules apply.
- **Policy Ambiguity**: If `f` or `y` are required for other untested attributes, manual verification may be needed.
- **No Override for Correct States**: Leave devices already in the correct state (e.g., `e` on) unchanged.

Current observations and environment feedback always override this skill.