# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Remote Meetings: Identify and enable devices required for a meeting with remote attendees based on venue policy and attribute definitions.

## Possible Strategies
Evaluate devices based on remote_attendees attribute and venue policy. Prioritize Video Conferencing Terminal (d) for remote access. Consider Door Occupancy Sign (b) for room status indication.

## Retrieved Lessons
- **multi-select-mr03-r15**: Remote attendees require Video Conferencing Terminal (d) for remote participation. Main lighting (a) and Door Occupancy Sign (b) are enabled as part of a fixed setup policy.
- **multi-select-mr03-r16**: Video Conferencing Terminal (d) is required for training sessions even without remote attendees, but this case does not involve training.
- **multi-select-mr03-r20**: Remote attendees with presentation require projector (c) and lectern amplification (e), but this case does not involve presentation.

## Execution Checklist
1. **Check Attributes**: remote_attendees is true, others are false.
2. **Enable Video Conferencing Terminal (d)**: Required for remote access.
3. **Consider Main Lighting (a)**: Enabled as part of fixed setup policy, but not explicitly required by attributes.
4. **Consider Door Occupancy Sign (b)**: Enabled in some cases but not explicitly required by attributes.
5. **Confirm Room Readiness**: Call `ready()` after enabling required devices.

## Cautions
- Policy may vary; always verify against venue-specific rules.
- Avoid unnecessary device enables.
- Ensure the final on-list contains exactly the required devices.