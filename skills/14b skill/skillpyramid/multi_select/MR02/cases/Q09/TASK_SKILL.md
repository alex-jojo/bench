# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with large groups (large_meeting=true) using attribute-based device enablement rules derived from historical patterns and retrieved skills.

## Possible Strategies
1. Enable main lighting (a) as a fixed requirement for all training sessions
2. Enable door occupancy sign (b) when large_meeting=true
3. Use shared attribute-based rules for device enablement
4. Avoid enabling devices not explicitly required by the policy

## Retrieved Lessons
- From multi-select-mr02-r09: Training sessions with large groups require main lighting (a) and door occupancy sign (b) when large_meeting=true
- From multi-select-mr02-r13: Main lighting (a) is always required for training sessions
- From multi-select-mr03-delegated: Lighting and occupancy sign are core requirements for training sessions

## Execution Checklist
1. Confirm training=true and large_meeting=true from booking profile
2. Enable device a (Main lighting) as required for all training sessions
3. Enable device b (Door occupancy sign) when large_meeting=true
4. Verify no other devices are required based on current attributes:
   - presentation=false → no projector (c) needed
   - remote_attendees=false → no video conferencing terminal (d) needed
   - breakout_groups=false → no lectern amplification (e) or shared whiteboard (f) needed
5. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based solely on device names
- Avoid enabling devices not explicitly required by the policy
- Verify final on-list matches exact required configuration
- Never enable devices for attributes not present in the booking profile

Current observations and environment feedback always override this skill.