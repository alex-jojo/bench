# Setup Meeting Room for Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with breakout groups and remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by breakout_groups and remote_attendees attributes.
2. Activate devices tied to these attributes (e.g., breakout room equipment, video conferencing).
3. Deactivate devices not required by the booking (e.g., training-specific or presentation equipment).
4. Verify all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Breakout groups (true)** require device `d` (e.g., breakout room equipment) per multi-select-mr12-r20.
- **Remote attendees (true)** require device `c` (e.g., video conferencing system) per multi-select-mr12-r20.
- **Training (false)** and **presentation (false)** rule out training-specific or presentation devices.
- **Large meeting (false)** and **breakout_groups (true)** mean no large meeting-specific devices are needed.

## Execution Checklist
1. **Check current on-list**: Devices `a` and `x` are already on.
2. **Activate required devices**:
   - Turn on `b` (e.g., whiteboard or collaboration tool) for remote attendees.
   - Turn on `c` (e.g., video conferencing system) for remote attendees.
   - Turn on `d` (e.g., breakout room equipment) for breakout groups.
3. **Deactivate unnecessary devices**:
   - Turn off `x` (e.g., training-specific device) as it is not required.
4. **Call `ready()`** once all required devices are on and others are off.

## Cautions
- Device IDs are environment-specific; always verify against current observations.
- Breakout groups may require additional devices not explicitly listed in the catalog.
- If `ready()` is called prematurely, the task may fail. Ensure all devices match the final on-list from successful attempts.
- The policy may require devices not explicitly tied to attributes (e.g., `d` for breakout groups), but this is inferred from trajectory evidence.