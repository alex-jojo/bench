# Setup Devices for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting by enabling the necessary devices based on the venue's fixed setup policy and attribute analysis.

## Possible Strategies
1. **Identify devices associated with the large_meeting attribute** (true in this case).
2. **Verify no conflicting requirements from other attributes** (presentation, remote_attendees, training, breakout_groups are all false).
3. **Confirm device requirements align with venue policy** (fixed setup for large meetings includes standard lighting and occupancy indicators).

## Retrieved Lessons
- **Large meetings require standard lighting (a) and door occupancy sign (b)** for room availability and safety.
- **Avoid assuming device requirements from attribute names**; verify necessity through policy and context.
- **Fixed setup policy** mandates devices based on attributes, even if not explicitly stated.

## Execution Checklist
1. **Enable Main lighting (a)** for large meeting requirements.
2. **Enable Door occupancy sign (b)** for large meeting requirements.
3. Call `ready()` to confirm the on-list contains exactly the required devices.

## Cautions
- **Do not assume devices are required based on attribute names**; verify through policy and context.
- **Ensure no extraneous devices are enabled** (e.g., projector, whiteboard link, music) as they may cause failure.
- **Current observations and environment feedback always override this skill.**

Current observations and environment feedback always override this skill.