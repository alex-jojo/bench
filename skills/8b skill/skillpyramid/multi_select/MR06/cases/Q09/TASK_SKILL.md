# Room Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting with training, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. **Identify Required Devices**: 
   - Turn **a** and **c** on (required for training).
   - Turn **b**, **e**, and **f** on (required for large meetings).
   - Keep **y** on (training requires it unless remote attendees are present).
2. **Adjust Based on Initial State**:
   - Compare current on-list (`c`, `e`, `f`, `y`) with target states.
   - Sequentially set switches using `set_device` and verify updates.
3. **Final Confirmation**:
   - Call `ready()` only when all required devices are on and others are off.

## Retrieved Lessons
- **Training + Large Meeting**: Requires **a**, **b**, **c**, **e**, **f**, and **y** to be on (from `device-setup-for-training-and-breakout-groups` and `multi-select-mr06-r08`).
- **General Off States**: Ensure **d** and **x** are off unless explicitly required (from `multi-select-mr06-r08` and `multi-select-mr06-r06`).
- **Remote Attendees**: Not applicable here (remote_attendees = false), so **y** remains on.

## Execution Checklist
- **Check Initial State**: Devices on are `c`, `e`, `f`, `y`.
- **Set Required Devices**:
  - `set_device("a", true)` → Turn **a** on (required for training).
  - `set_device("b", true)` → Turn **b** on (required for large meetings).
- **Verify Updates**:
  - Confirm **a** and **b** are now on.
  - Ensure **d** and **x** remain off.
- **Final Step**: Call `ready()` when all required devices are on and others are off.

## Cautions
- **Initial State Match**: If all required devices are already on, `ready()` can be called immediately.
- **Policy Conflicts**: Avoid overriding rules for `breakout_groups` (false here) or `presentation` (false here).
- **Sequential Adjustments**: Set one switch at a time and verify the updated on-list after each change.

Current observations and environment feedback always override this skill.