# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms based on breakout groups and remote attendees attributes, ensuring all required devices are enabled and the room is marked as ready.

## Possible Strategies
1. Enable base devices (a, b) for lighting and occupancy indication.
2. Enable video conferencing terminal (d) for remote attendees.
3. Enable shared whiteboard link (f) for breakout groups.
4. Confirm room readiness with the `ready()` call.

## Retrieved Lessons
- **device-requirements-training-remote-breakout**: Prioritize video conferencing (d) and shared whiteboard (f) for remote breakout sessions.
- **device-requirements-large-meetings**: Use base devices (a, b) for occupancy and visibility, even without training.
- **device-requirements-training-remote-presentation**: Avoid projector (c) and lectern amplification (e) when presentation is false.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for room visibility.
2. **Enable Door occupancy sign (b)**: Always required for occupancy indication.
3. **Enable Video conferencing terminal (d)**: Required for remote attendees (`remote_attendees = true`).
4. **Enable Shared whiteboard link (f)**: Required for breakout groups (`breakout_groups = true`).
5. **Call ready()**: Confirm the room is configured correctly.

## Cautions
- Do not assume base devices (a, b) are already enabled; enable them explicitly.
- Exclude projector (c) and lectern amplification (e) since `presentation = false` and `training = false`.
- Avoid enabling unnecessary devices to prevent configuration errors.

Current observations and environment feedback always override this skill.