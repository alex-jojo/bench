# Room Setup for Presentation, Breakout Groups, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (presentation, breakout groups, remote attendees) to ensure all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Presentation (true)** → Device `a` must be on.
   - **Breakout Groups (true)** → Devices `b`, `e`, `f` must be on.
   - **Remote Attendees (true)** → Device `y` must be off.
2. **Adjust Devices**: 
   - Turn on devices not already on (`e`).
   - Turn off devices not required (`c`, `d`).
3. **Confirm Readiness**: Call `ready()` after all adjustments.

## Retrieved Lessons
- **device-setup-for-training-and-breakout-groups**: Breakout groups require `b`, `e`, `f` to be on. Remote attendees require `y` to be off.
- **multi-select-mr06-r12**: Presentation and remote attendees require `a` and `b` to be on, `y` off.
- **multi-select-mr06-r06**: Remote attendees and breakout groups require `y` off, `d` and `f` on (but `d` is not explicitly required here).

## Execution Checklist
1. **Check `e`**: If off, call `set_device("e", true)`.
2. **Check `c`**: If on, call `set_device("c", false)`.
3. **Check `d`**: If on, call `set_device("d", false)`.
4. **Verify `y`**: Ensure it is off (already correct in initial state).
5. **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- **Unresolved Conflicts**: If `d` is required by an untested attribute (e.g., `training`), it may need to stay on. Verify based on environment feedback.
- **Policy Gaps**: The policy does not explicitly link `c` to any attribute, so turning it off is assumed unless evidence suggests otherwise.
- **Remote Attendees**: Ensure `y` remains off unless explicitly required by another attribute (not tested here).

Current observations and environment feedback always override this skill.