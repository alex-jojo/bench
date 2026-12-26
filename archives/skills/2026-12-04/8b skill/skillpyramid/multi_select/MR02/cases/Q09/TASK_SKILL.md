# Meeting Room Setup by Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes using predefined device policies and verify the final state.

## Possible Strategies
1. Analyze booking attributes (`training`, `large_meeting`) and apply device rules from the policy.
2. Identify devices that need to be turned on/off based on attribute values.
3. Adjust devices one at a time using `set_device`, confirming each change.
4. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Training sessions** require devices `a`, `b`, and `c` to be **on** (from `device-configuration-policy`).
- **Large meetings** require device `e` to be **on** (from `device-configuration-policy`).
- Devices `f` and `y` are **not explicitly required** for `training` and `large_meeting` but may remain as-is if not overridden.

## Execution Checklist
1. **Check Initial State**: Devices `c`, `e`, `f`, `y` are on. Devices `a` and `b` are off.
2. **Activate Required Devices**:
   - Turn **`a` on** (required for `training`).
   - Turn **`b` on** (required for `training`).
   - Confirm `c` and `e` are already on (required for `training` and `large_meeting`).
3. **Verify Non-Required Devices**:
   - Leave `f` and `y` as-is (no policy rule mandates changes for `training` and `large_meeting`).
4. **Final Confirmation**: Call `ready()` when all required devices are on and others are off.

## Cautions
- Ensure no conflicting rules override the policy (e.g., `presentation` or `remote_attendees` are false, so their rules do not apply).
- If `f` or `y` need adjustment, check for unaccounted policy rules (e.g., `breakout_groups` or `remote_attendees`).
- Reserve one call to `ready()` for final confirmation.

Current observations and environment feedback always override this skill.