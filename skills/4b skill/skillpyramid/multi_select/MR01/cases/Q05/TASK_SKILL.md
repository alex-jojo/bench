# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for remote attendees by enabling devices required by venue policy and booking attributes.

## Possible Strategies
1. Identify devices required by remote_attendees (true) and venue-fixed policies.
2. Exclude devices not explicitly required by attributes or policies.
3. Confirm device list via `ready()` call after enabling required devices.

## Retrieved Lessons
- **Remote attendees (true)** require **video conferencing terminal (d)**.
- **Door occupancy sign (b)** is always required per venue policy.
- **Lectern amplification (e)** is excluded due to no presentation.
- **Background music (x)** and **decorative lights (y)** are not required for small meetings.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote attendance.
2. **Enable door occupancy sign (b)** per venue-fixed policy.
3. Call `ready()` to confirm devices are correctly enabled.

## Cautions
- Avoid assuming devices are required unless explicitly tied to attributes or policies.
- Ensure no unnecessary devices (e.g., background music) are included.
- Venue-fixed policies (e.g., door sign) take precedence over attribute-based rules when conflicting.

Current observations and environment feedback always override this skill.