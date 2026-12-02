# Room Setup Policy Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes when no special requirements (presentation, training, breakout groups, etc.) are indicated. Ensures all required devices are on and others are off.

## Possible Strategies
1. **Analyze booking attributes**: All attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false for a standard meeting.
2. **Apply policy rules**:
   - **Device `e`**: Must be off when `large_meeting` is false (confirmed by historical records).
   - **Devices `a`, `b`, `d`**: Remain on if not explicitly required to be off (no conflicting attributes).
3. **Adjust devices**: Turn off `e` if it's on, leave others as-is unless policy requires changes.
4. **Confirm readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr06-r03**: For standard meetings, `e`, `f`, `y` are off. This confirms `e` must be turned off.
- **device-setup-for-training-and-breakout-groups**: Defaults to keeping `a`, `b`, `d` on when no training or breakout groups are active.
- **multi-select-mr06-r06**: Confirms `e` is off for small meetings (`large_meeting: false`).

## Execution Checklist
- **Check device `e`**: If on, turn it off using `set_device("e", false)`.
- **Verify other devices**: Ensure `a`, `b`, `d` remain on unless policy requires otherwise.
- **Call `ready()`**: After adjustments, confirm all required devices are on and others are off.

## Cautions
- **Unresolved dependencies**: If `a`, `b`, or `d` are not required, they should be turned off. However, historical data lacks explicit rules for this scenario.
- **Policy gaps**: The skill assumes `e` is the only device needing adjustment. Other devices may require changes if attributes are misinterpreted.
- **Task failure**: If `e` remains on or other devices are incorrectly adjusted, the final `task_success` may fail. Double-check policy alignment.

Current observations and environment feedback always override this skill.