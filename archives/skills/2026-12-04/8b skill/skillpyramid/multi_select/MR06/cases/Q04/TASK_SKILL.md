# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (presentation, remote_attendees, breakout_groups) and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. **Analyze booking attributes**: Check `presentation`, `remote_attendees`, `breakout_groups`, `large_meeting`, and `training` values.
2. **Identify required devices**:
   - For `breakout_groups` = true: Ensure **b**, **e**, and **f** are on.
   - For `remote_attendees` = true: Ensure **y** is off.
   - For `presentation` = true: Ensure **a** is on.
   - For `large_meeting` = false: Turn **d** off if not required.
3. **Adjust devices sequentially** using `set_device` tool.
4. **Confirm final configuration** with `ready()` call.

## Retrieved Lessons
- **device-setup-for-training-and-breakout-groups**: Prioritize **b**, **e**, **f** for breakout groups; turn **y** off for remote attendees.
- **multi-select-mr06-r06**: Avoid setting **x** unless explicitly required by large_meeting or remote_attendees.
- **multi-select-mr06-r12**: Confirm **a**, **b**, **e** are on for presentation and training; ensure **f**, **y** are off.

## Execution Checklist
- **Check initial state**: Devices on are `a`, `b`, `d`, `e` (from observation).
- **Action 1**: `set_device("f", true)` → Turn **f** on (required for breakout groups).
- **Action 2**: `set_device("d", false)` → Turn **d** off (not required for small meetings).
- **Verify**: Confirm **a**, **b**, **e**, **f** are on; **d**, **y** are off.
- **Final Step**: Call `ready()` when all required devices are on and others are off.

## Cautions
- **Avoid redundant changes**: Do not toggle devices already in the correct state.
- **Prioritize conflicts**: If attributes conflict (e.g., `large_meeting` vs. `breakout_groups`), follow explicit requirements from `breakout_groups`.
- **Monitor calls_left**: Reserve one call for the final `ready()` action.
- **Handle untested cases**: If **x** or **f** states are ambiguous, follow the pattern of turning **f** on for breakout groups and **x** off for remote attendees.

Current observations and environment feedback always override this skill.