# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees, ensuring devices are on/off according to a fixed policy tied to at most two attributes.

## Possible Strategies
1. Identify devices required for remote_attendees (true) and other attributes (all false).
2. Activate devices required by remote_attendees.
3. Deactivate devices not required by any attribute.
4. Confirm all required devices are on and others are off via `ready()`.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Use attribute-based device selection for remote_attendees.
- **room-configuration-policy-attribute-combinations**: Apply device state logic based on attribute combinations.

## Execution Checklist
1. Check current on-list: `["a", "x"]`.
2. Verify if `a` is required for remote_attendees (true) → leave on.
3. Verify if `x` is required by any attribute (false) → turn off.
4. Call `ready()` once all required devices are on and others are off.

## Cautions
- Assumes device catalog maps remote_attendees to specific devices (e.g., `a`).
- If `x` is required by an unaccounted attribute, this setup may fail.
- Always verify device IDs match the catalog before toggling.
- Current observations override policy logic; adjust based on real-time feedback.