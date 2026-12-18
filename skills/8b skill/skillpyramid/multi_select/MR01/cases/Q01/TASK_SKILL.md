# Setup Room with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configures room devices for standard meetings with no active flags (presentation, remote_attendees, training, large_meeting, breakout_groups all false).

## Possible Strategies
- Analyze inactive flags to identify minimal device requirements
- Enable devices based on venue policy and reference material
- Confirm room readiness with final check

## Retrieved Lessons
- **multi-select-mr01-r18**: Training sessions with breakout groups require foundational lighting and door sign, but these flags are false here.
- **device-requirements-for-large-meetings**: Large meetings require main lighting and door sign, but large_meeting is false.
- **multi-select-mr01-r06**: Small meetings without training/presentations/remote attendees require main lighting and door sign.
- **multi-select-mr01-r20**: Meetings with presentation/remote attendees require projector and video conferencing, but these flags are false.

## Execution Checklist
1. **Verify flags**: Confirm all flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
2. **Enable main lighting (a)**: Required for basic room illumination (supported by multiple skills)
3. **Enable door occupancy sign (b)**: Required by venue policy for all meetings (per trajectory R06 and R18)
4. **Confirm readiness**: Call `ready()` when on-list contains exactly the required devices

## Cautions
- No active flags may require minimal or no devices
- Avoid assuming device requirements from flag names
- Venue policy may require door occupancy sign for all meetings
- Main lighting is mandatory for basic room function

Current observations and environment feedback always override this skill.