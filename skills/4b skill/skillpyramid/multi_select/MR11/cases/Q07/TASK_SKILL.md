# Training with Small In-Person Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a reusable setup for small in-person training sessions, ensuring essential devices are always enabled based on the booking attributes.

## Possible Strategies
- Identify devices required for training sessions with no large meetings, no breakout groups, and no remote attendees.
- Enable main lighting (a) as part of the fixed setup policy.
- Enable a shared whiteboard link (f) for collaborative note-taking during training.
- Enable a door occupancy sign (b) as part of the venue's fixed setup policy.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Provides a base for enabling main lighting (a), door occupancy sign (b), projector (c), and lectern amplification (e) for large meetings, but this is not applicable here since large_meeting is false.
- **multi-select-mr11-r08**: Suggests enabling main lighting (a), lectern amplification (e), and shared whiteboard link (f) for training with breakout groups, but breakout_groups is false here.
- **multi-select-mr11-r07**: Indicates that main lighting (a), door occupancy sign (b), and shared whiteboard link (f) are enabled for training with large meetings and breakout groups, but this is adjusted for small in-person settings.

## Execution Checklist
1. **Enable main lighting (a)**: Required by the venue's fixed setup policy for any meeting.
2. **Enable door occupancy sign (b)**: Part of the fixed setup policy, likely to indicate room availability.
3. **Enable shared whiteboard link (f)**: Required for collaborative note-taking during training sessions.
4. **Call ready()**: Confirm the room is ready with exactly the enabled devices.

## Cautions
- Do not assume device requirements based on names alone; verify against the booking attributes and historical policies.
- Ensure no extra or missing devices are enabled; the on-list must contain exactly the required devices.
- The fixed setup policy may include devices like main lighting (a) and door occupancy sign (b) regardless of attributes.
- Avoid enabling devices not explicitly required by the booking attributes, such as projector (c) or lectern amplification (e) when no presentation or amplification is planned.