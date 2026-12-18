# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings based on presentation and remote attendance attributes, following the venue's fixed setup policy.

## Possible Strategies
1. Analyze the `presentation` attribute to determine required devices
2. Enable devices sequentially based on attribute requirements
3. Confirm room readiness with the final `ready()` call

## Retrieved Lessons
- **Presentation Requirements**: When `presentation = true`, the projector (c) is required. Lectern amplification (e) is only needed if `large_meeting = true` (which it is not in this case).
- **Remote Attendance**: Video conferencing terminal (d) is only required when `remote_attendees = true` (which it is not here).
- **Training Sessions**: The `training` attribute is false, so training-specific devices like the shared whiteboard link (f) are not required.
- **Large Meetings**: Since `large_meeting = false`, foundational devices like main lighting (a) and door occupancy sign (b) are not needed.

## Execution Checklist
1. **Check presentation status**: Since `presentation = true`, enable **Projector (c)** 
2. **Verify other attributes**: 
   - `remote_attendees = false` → Skip video conferencing terminal (d)
   - `training = false` → Skip training-specific devices
   - `large_meeting = false` → Skip foundational devices (a, b)
3. **Enable required devices**: 
   - Call `enable_device("c")` for the projector
4. **Confirm readiness**: 
   - Call `ready()` to finalize the setup

## Cautions
- Do not enable devices based on their names alone; strictly follow attribute-based requirements
- The `large_meeting` attribute is false, so avoid enabling foundational devices (a, b)
- The `training` attribute is false, so training-specific devices like the shared whiteboard link (f) are unnecessary
- The `presentation` attribute is true, so the projector (c) is required

Current observations and environment feedback always override this skill.