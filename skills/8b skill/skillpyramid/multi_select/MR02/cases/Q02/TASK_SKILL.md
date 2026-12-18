# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable required devices for a meeting room setup based on presentation status and attendance attributes, then confirm readiness.

## Possible Strategies
1. **Analyze Attributes**: Check `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` to identify required devices.
2. **Enable Devices**: Activate devices sequentially based on the fixed venue policy.
3. **Confirm Readiness**: Use `ready()` after enabling all required devices.

## Retrieved Lessons
- **Projector (c)** is required for presentations (`presentation = true`).
- **Lectern amplification (e)** supports audio for in-person meetings with presentations.
- **Video conferencing terminal (d)** is excluded when `remote_attendees = false`.
- **Main lighting (a)** is not explicitly required here, as the policy focuses on presentation-specific needs.

## Execution Checklist
1. **Check Presentation Status**: Since `presentation = true`, enable **Projector (c)**.
2. **Enable Lectern Amplification (e)**: Required for audio support in in-person meetings with presentations.
3. **Exclude Unnecessary Devices**: Skip **Video conferencing terminal (d)** due to `remote_attendees = false`.
4. **Confirm Readiness**: Call `ready()` after enabling all required devices.

## Cautions
- **No Remote Attendees**: Avoid enabling devices for remote participation (e.g., `d`).
- **Small Meeting**: Ensure no large-meeting-specific devices (e.g., `b`) are activated.
- **No Training**: Skip training-related devices (e.g., `f`).

Current observations and environment feedback always override this skill.