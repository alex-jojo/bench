# Remote Attendee Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven device setup for meetings with remote attendees, aligning with the venue's policy that device states depend on up to two booking attributes.

## Possible Strategies
1. Use the `remote_attendees` attribute and any active secondary attribute (e.g., `presentation`, `training`) to determine device states.
2. Apply rules from historical instances where `remote_attendees: true` influenced device configurations (e.g., turning off devices not needed for remote setups).

## Retrieved Lessons
- **attribute-based-device-configuration**: Device states are determined by up to two booking attributes. For example, `remote_attendees` may interact with `presentation` or `training` to define device requirements.
- **multi-select-mr07-r13**: When `remote_attendees: false`, devices `d` and `y` were turned off. This implies that when `remote_attendees: true`, these devices might be required.
- **multi-select-mr07-r05**: When `remote_attendees: true` and `breakout_groups: true`, devices `d`, `e`, and `f` were turned on. This suggests that `d` is likely required for remote meetings, even without `breakout_groups`.

## Execution Checklist
1. **Identify Active Attributes**: Confirm `remote_attendees: true` and check if any other attributes (e.g., `presentation`, `training`, `large_meeting`, `breakout_groups`) are active.
2. **Determine Required Devices**:
   - If `remote_attendees: true` alone is active, prioritize devices typically needed for remote setups (e.g., cameras, projectors, microphones).
   - If other attributes are active, use rules from historical instances (e.g., `remote_attendees + presentation` may require additional devices).
3. **Toggle Devices**:
   - Turn **on** devices required for remote meetings (e.g., `d` based on R13 and R05).
   - Turn **off** devices not needed for remote setups (e.g., `x` and `y` if they are for in-person use).
4. **Verify Configuration**:
   - Ensure all required devices are on and others are off.
   - Call `ready()` only when the final configuration matches the policy.

## Cautions
- Device mappings to attributes are inferred from limited historical data; conflicts may arise if assumptions are incorrect.
- Avoid toggling devices unrelated to `remote_attendees` (e.g., `a`, `b` may be baseline essentials and should remain on unless explicitly required by other attributes).
- Limited to 12 action calls; prioritize critical adjustments first.

Current observations and environment feedback always override this skill.