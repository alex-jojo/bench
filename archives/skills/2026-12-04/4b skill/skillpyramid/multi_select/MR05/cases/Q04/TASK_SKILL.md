# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to booking attributes (breakout_groups, presentation, remote_attendees) and confirm the room is ready.

## Possible Strategies
1. **Map Attributes to Devices**: Identify devices required by the booking attributes (e.g., breakout_groups, presentation, remote_attendees).
2. **Apply Policy Rules**: Set devices to "on" if required by the attributes, and "off" if not required.
3. **Validate Configuration**: Confirm all required devices are on and others are off using `ready()`.

## Retrieved Lessons
- **Device a** is on for **presentation** and **remote_attendees**.
- **Device b** is on for **breakout_groups**.
- **Device d** is on for **remote_attendees**.
- **Device e** is on for **presentation** and **remote_attendees**.
- **Device c** is off as it is not required by any attributes.
- **Device f** is off as it is not required by any attributes.

## Execution Checklist
- **Check Attributes**: Confirm breakout_groups (true), presentation (true), remote_attendees (true).
- **Verify Devices**: 
  - **a**: On (required by presentation and remote_attendees).
  - **b**: On (required by breakout_groups).
  - **d**: On (required by remote_attendees).
  - **e**: On (required by presentation and remote_attendees).
  - **c**: Off (not required by any attributes).
  - **f**: Off (not required by any attributes).
- **Call ready()**: If all required devices are on and others are off, call `ready()` to confirm readiness.

## Cautions
- Only adjust devices that are not already in the correct state.
- Ensure no device is required by more than two attributes.
- Always call `ready()` exactly once to finalize the configuration.
- Current observations and environment feedback always override this skill.