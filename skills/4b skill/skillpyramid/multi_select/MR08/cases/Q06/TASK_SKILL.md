# Meeting Room Device Selection for Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for a meeting with remote attendees and breakout groups based on the provided attributes.

## Possible Strategies
1. Use the attribute-to-device-mapping framework to determine required devices.
2. Enable devices directly tied to the attributes: remote_attendees and breakout_groups.
3. Exclude untested devices unless explicitly justified by policy.

## Retrieved Lessons
- **attribute-to-device-mapping**: Maps attributes to devices (e.g., remote_attendees → video conferencing terminal (d), breakout_groups → shared whiteboard link (f)).
- **multi-select-mr08-r07**: Delegates device selection for remote_attendees and breakout_groups.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote_attendees.
2. **Enable shared whiteboard link (f)** for breakout_groups.
3. **Exclude** untested devices (b, x, y) unless policy-specific.
4. Confirm the on-list contains only [d, f].
5. Call `ready()` after enabling required devices.

## Cautions
- Do not assume device requirements based on names alone.
- Follow policy guidelines strictly; exclude untested devices.
- Ensure the final on-list matches exactly the required devices.