# Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings based on attributes like large_meeting, remote_attendees, and training status using conditional logic and historical patterns.

## Possible Strategies
Evaluate device requirements using conditional logic based on meeting attributes (large_meeting, remote_attendees, etc.) and historical patterns from training bookings. Enable devices sequentially and confirm readiness only when the on-list matches the exact required devices.

## Retrieved Lessons
- **device-configuration-logic**: Determine required devices based on meeting attributes. For example, enable `b` (Door occupancy sign) when `large_meeting` is true.
- **meeting-device-configuration-policy**: Use conditional evaluation of device requirements. Ensure all enabled devices align with the policy for the given attribute combination.
- **multi-select-mr01-r17**: When `large_meeting` is true, `b` (Door occupancy sign) is required. Avoid enabling unnecessary devices like `x` (Background music) which caused task failure in historical records.
- **multi-select-mr01-r06**: Device `b` is required when `large_meeting` is true, even without `breakout_groups`. Avoid enabling devices not required by the current attribute combination.

## Execution Checklist
1. **Assess meeting attributes**: Confirm `large_meeting` is true, others (presentation, remote_attendees, training, breakout_groups) are false.
2. **Evaluate device requirements**: 
   - Enable `b` (Door occupancy sign) for `large_meeting` true.
   - Do not enable devices not required by the current attribute combination (e.g., `d`, `f`, `a`, `e`).
3. **Enable required devices**: Use `enable_device("b")` to turn on the Door occupancy sign.
4. **Confirm readiness**: Use `ready()` only when the on-list contains exactly the required devices (`b`).

## Cautions
- Do not assume device necessity based solely on name (e.g., `a` or `e` might not be required without presentation/training).
- Historical records show training bookings start with all devices off; ensure no devices are enabled unnecessarily.
- The policy may require devices not directly implied by attribute names (e.g., `b` for `large_meeting` even without `breakout_groups`).

Current observations and environment feedback always override this skill.