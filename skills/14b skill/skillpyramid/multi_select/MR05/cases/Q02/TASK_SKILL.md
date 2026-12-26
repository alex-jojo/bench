# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to the venue's fixed setup policy based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).

## Possible Strategies
1. Evaluate booking attributes against device requirements using the venue's policy.
2. Enable only devices explicitly required by the policy for the current attribute combination.
3. Confirm readiness with ready() after enabling all required devices.

## Retrieved Lessons
- **enable-main-lighting-and-door-occupancy-for-large-meetings**: Core lighting/occupancy devices (a and b) are critical for large meetings (large_meeting=true), but not required when large_meeting=false.
- **multi-select-mr05-r12**: When presentation=true, projector (c) is required regardless of other attributes. Video conferencing terminal (d) is only required when remote_attendees=true. Lectern amplification (e) is only required when training=true.

## Execution Checklist
1. **Analyze attributes**: Confirm current booking attributes (presentation=true, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false).
2. **Map attributes to devices**:
   - presentation=true → Enable projector (c).
   - remote_attendees=false → Do not enable video conferencing terminal (d).
   - training=false → Do not enable lectern amplification (e).
   - large_meeting=false → Do not enable main lighting (a) or door occupancy sign (b).
   - breakout_groups=false → Do not enable shared whiteboard link (f).
3. **Enable required devices**: 
   - Call enable_device("c") for the projector.
4. **Confirm readiness**: 
   - Call ready() after enabling all required devices.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "projector" does not automatically imply requirement).
- Strictly follow the venue's fixed policy and attribute mappings; do not infer requirements from partial evidence.
- Verify all device requirements against the current booking's attributes to avoid including extra devices (which causes task failure).

Current observations and environment feedback always override this skill.