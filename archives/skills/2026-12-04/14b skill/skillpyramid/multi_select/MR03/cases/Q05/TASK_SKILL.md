# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the fixed setup policy when remote attendees are present, ensuring all required devices are on and others are off.

## Possible Strategies
Evaluate each device against booking attributes (remote_attendees = true, others = false) using rules derived from historical data. Apply incremental adjustments to device states and confirm readiness when all targets are met.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Provides pattern for evaluating devices against booking attributes, emphasizing up to two attributes per device decision.
- **multi-select-mr03-r11**: Suggests that remote_attendees + training may require devices a, b, c, d on, but this scenario lacks training.
- **multi-select-mr03-r15**: Indicates remote_attendees + training may require a and b on, but training is false here.
- **multi-select-mr03-r16**: Shows that when remote_attendees is true and presentation is true, devices a, b, c, d are on and f, x are off. Presentation is false here.
- **multi-select-mr03-r20**: Suggests that when breakout_groups is true, x and y are off, but this is not applicable here.

## Execution Checklist
1. **Evaluate current state**: Devices a and x are on.
2. **Determine target states**:
   - Based on historical data, remote_attendees likely requires devices a and b to be on.
   - Device x may need to be off if remote_attendees alone dictates its state.
3. **Adjust devices**:
   - If x is not required, turn it off using `set_device("x", false)`.
   - Ensure no other devices are on (e.g., b, c, d, f, y).
4. **Confirm readiness**:
   - Call `ready()` only when all required devices are on and others are off.

## Cautions
- No explicit rule exists for remote_attendees alone; decisions rely on inferred patterns from historical data.
- Incorrect assumptions about device states may prevent task success despite correct actions.
- Always verify that the final on-list matches the target derived from attribute rules.

Current observations and environment feedback always override this skill.