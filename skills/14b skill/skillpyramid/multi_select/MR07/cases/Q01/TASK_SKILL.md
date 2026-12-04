# Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply room-setup-policy to configure devices based on booking attributes and initial state, ensuring all required devices are on and non-required devices are off.

## Possible Strategies
Evaluate device states against booking attributes using attribute-based rules. When no attributes are active, assume default off-state for all devices. Adjust devices sequentially and confirm readiness when target state is achieved.

## Retrieved Lessons
- **attribute-based-device-configuration**: Device states depend on up to two booking attributes. When no attributes are active, devices should be in their default off-state.
- **multi-select-mr07-r13**: When no attributes are active (e.g., training: false, breakout_groups: false), devices like d and y are turned off.
- **multi-select-mr07-r05**: When no attributes are active, devices not explicitly required by any rule should be off.

## Execution Checklist
1. **Verify Booking Attributes**: Confirm all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. **Determine Target Device States**: 
   - No attributes active → all devices should be off.
   - Current on-list: [a, b, d, e] → these must be turned off.
3. **Adjust Devices**:
   - Use `set_device(device, false)` for each device in the on-list.
   - Confirm each change with updated on-list.
4. **Confirm Readiness**:
   - After all devices are off, call `ready()` to finalize.

## Cautions
- Assumes default off-state for devices when no attributes are active (as no explicit rules apply).
- If future evidence shows certain devices should be on without attributes, this logic must be revised.
- Always validate against the current booking's policy and historical records if conflicts arise.

Current observations and environment feedback always override this skill.