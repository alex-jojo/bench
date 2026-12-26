# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with remote attendees based on venue policy and attribute requirements.

## Possible Strategies
Determine required devices based on the `remote_attendees` attribute and fixed venue policy. Enable only necessary devices before confirming readiness.

## Retrieved Lessons
- "multi-select-mr05-r12" confirms that video conferencing terminal (d) is required when `remote_attendees = true`.
- "enable-main-lighting-and-door-occupancy-for-large-meetings" shows device enablement pattern for large meetings, but not applicable here since `large_meeting = false`.

## Execution Checklist
1. Verify `remote_attendees = true` from initial observation
2. Enable device `d` (Video conferencing terminal) for remote connectivity
3. Confirm no other attributes (presentation, training, large_meeting, breakout_groups) require additional devices
4. Use `ready()` to confirm room readiness after enabling required devices

## Cautions
- Do not assume device requirements based on attribute names alone; follow venue policy strictly
- Verify no extra devices are enabled (e.g., projector, lectern amplification, lighting/occupancy)
- Only apply device enablement patterns from retrieved skills when their conditions match current attributes

Current observations and environment feedback always override this skill.