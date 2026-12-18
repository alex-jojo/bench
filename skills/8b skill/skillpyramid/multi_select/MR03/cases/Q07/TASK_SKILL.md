# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions using attribute-specific rules to ensure all required devices are enabled while avoiding unnecessary ones.

## Possible Strategies
1. **Identify Training Requirements**: Since `training = true` and `remote_attendees = false`, prioritize devices tied to training sessions.
2. **Enable Lighting and Signage**: Activate main lighting (a) and door occupancy sign (b) for training sessions as per attribute-based rules.
3. **Amplification for Training**: Enable lectern amplification (e) for training sessions, as it supports in-person instruction.
4. **Exclude Remote Tools**: Avoid video conferencing terminal (d) since `remote_attendees = false` and training-specific rules do not mandate it.
5. **Confirm Readiness**: Finalize with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Attribute-Driven Rules**: Use `training = true` to enable main lighting (a), door occupancy sign (b), and lectern amplification (e) as per the shared rule set.
- **Exclusion of Remote Tools**: For in-person training (`remote_attendees = false`), exclude video conferencing terminal (d) to align with policy.
- **No Breakout Groups**: Since `breakout_groups = false`, avoid shared whiteboard link (f) and projector (c) as they are tied to breakout scenarios.

## Execution Checklist
- **Enable Main Lighting (a)**: Required for training sessions to ensure visibility.
- **Enable Door Occupancy Sign (b)**: Indicates the room is in use for training.
- **Enable Lectern Amplification (e)**: Supports clear audio for in-person training.
- **Call ready()**: Confirm the room is set up once all required devices are enabled.

## Cautions
- **Avoid Unnecessary Devices**: Do not enable video conferencing terminal (d) or projector (c) unless `remote_attendees = true` or `presentation = true`.
- **Policy Exceptions**: Training sessions may require specific devices beyond standard meeting setups, but these are explicitly tied to attributes.
- **Attribute Dependencies**: Verify all devices against the full set of attributes, not just the training flag, to avoid missing requirements.

Current observations and environment feedback always override this skill.