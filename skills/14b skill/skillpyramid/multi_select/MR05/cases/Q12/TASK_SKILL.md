# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Environment-configuration for meeting rooms based on booking attributes, ensuring required devices are on and non-required devices are off.

## Possible Strategies
1. Evaluate booking attributes (remote_attendees: true, others false)
2. Apply provisional rules from historical data where applicable
3. Adjust devices to match inferred target states
4. Confirm final state with `ready()`

## Retrieved Lessons
- **room-configuration-policy**: Abstract schema for attribute-driven device state rules
- **multi-select-mr05-r09**: Device `b` remains on regardless of attributes; `d` and `x` may be off when remote_attendees is false
- **multi-select-mr05-r08**: When remote_attendees is true, device `f` must be off (though not in current catalog)
- **multi-select-mr05-r07**: Device `a` and `b` may be required when remote_attendees is true (even if training is false)

## Execution Checklist
1. **Assess initial state**: Devices a, b, d, x, y are on
2. **Apply attribute rules**:
   - `remote_attendees: true` → Devices `b`, `d`, `x` likely required (based on R09 and R08)
   - `presentation: false`, `training: false`, `large_meeting: false`, `breakout_groups: false` → No additional triggers
   - Device `a` may be non-required (since presentation is false, and no rule links `a` to remote_attendees alone)
   - Device `y` may be non-required (no rule explicitly requires it under current attributes)
3. **Adjust devices**:
   - Turn off `a` (initially on but not required)
   - Turn off `y` (initially on but not required)
   - Ensure `b`, `d`, `x` remain on
4. **Verify final state**:
   - All required devices (`b`, `d`, `x`) are on
   - Non-required devices (`a`, `y`) are off
   - Call `ready()` to confirm

## Cautions
- Rules are provisional and based on limited historical data
- No explicit rule for device `a` when remote_attendees is true alone
- Device `y` may be required in other attribute combinations not tested here
- Always validate against current observation and environment feedback

Current observations and environment feedback always override this skill.