# Device Assignment for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large in-person meeting based on venue policies and attribute mapping.

## Possible Strategies
1. **Fixed Policy**: Always enable `b (Door occupancy sign)`.
2. **Attribute Mapping**: 
   - `large_meeting: true` → Enable `a (Main lighting)`.
   - `training: false`, `presentation: false`, `remote_attendees: false`, `breakout_groups: false` → No additional devices required.

## Retrieved Lessons
- **Fixed Policy**: Door occupancy sign (`b`) is always enabled.
- **Large Meeting Requirement**: Main lighting (`a`) is required for visibility in large groups.
- **Exclusion of Unnecessary Devices**: Projector (`c`), video conferencing terminal (`d`), lectern amplification (`e`), shared whiteboard link (`f`), background music (`x`), and decorative lights (`y`) are not required based on the current attributes.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings.
2. **Enable Door Occupancy Sign (b)**: Always required by venue policy.
3. **Confirm Room Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Avoid assuming device needs based on attribute names; verify against venue policies and historical records.
- Ensure no extra devices are enabled beyond the required ones (a and b).
- The final on-list must contain exactly the required devices; missing or extra devices cause failure.