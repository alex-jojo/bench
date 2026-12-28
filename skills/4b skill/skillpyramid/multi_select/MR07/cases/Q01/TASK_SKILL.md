# Setup Meeting Room Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable room devices for a meeting based on booking attributes and venue policy, ensuring only required devices are active.

## Possible Strategies
1. Evaluate booking attributes to identify required devices.
2. Map attributes to device requirements using the fixed setup policy.
3. Enable required devices sequentially.
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **enable-devices-based-on-attributes**: Always requires main lighting (a) for any meeting.
- **multi-select-mr07-r06**: Breakout groups require shared whiteboard (f), but this is false in current context.
- **multi-select-mr07-r09**: Fixed setup devices (e.g., b) are enabled by default if untested, but only if policy mandates.

## Execution Checklist
1. **Check attributes**: All are false (presentation, training, remote_attendees, breakout_groups, large_meeting).
2. **Map to devices**:
   - **Main lighting (a)**: Always required per policy.
   - **Shared whiteboard (f)**: Not required (breakout_groups = false).
   - **Other devices (b, c, d, e, x, y)**: Not tied to attributes or policy.
3. **Enable devices**:
   - Call `enable_device("a")`.
4. **Confirm readiness**:
   - Call `ready()` after enabling required devices.

## Cautions
- Only enable devices explicitly tied to attributes or fixed setup policy.
- Do not assume devices are required based on attribute names alone.
- Fixed setup devices (e.g., b) are enabled by default if untested, but only if policy mandates.
- Missing or extra devices cause failure; ensure on-list contains exactly the required devices.

Current observations and environment feedback always override this skill.