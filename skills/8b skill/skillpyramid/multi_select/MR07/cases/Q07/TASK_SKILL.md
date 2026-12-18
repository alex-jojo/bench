# Device Requirements for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions by applying attribute-to-device mappings to determine required equipment based on meeting attributes.

## Possible Strategies
1. Enable devices `c` (Projector) and `e` (Lectern amplification) for training sessions, as mandated by the attribute-to-device-mappings policy
2. Verify no other devices are required based on the current profile (training=true, presentation=false, remote_attendees=false, large_meeting=false, breakout_groups=false)
3. Confirm room readiness with the final `ready()` call

## Retrieved Lessons
- Training sessions require `e` (Lectern amplification) and `c` (Projector) for audio/visual support regardless of presentation status
- Other devices like `d` (Video conferencing terminal) and `f` (Shared whiteboard link) are excluded when their corresponding attributes (remote_attendees, breakout_groups) are false
- The policy explicitly states training requires audio/visual support even without explicit presentation

## Execution Checklist
- Enable device `c` (Projector) first - this is rewarded in historical trajectories (R08, R11)
- Enable device `e` (Lectern amplification) next - confirmed as required for training sessions
- Call `ready()` after both devices are enabled
- Verify the on-list contains exactly `c` and `e` before confirming readiness

## Cautions
- Do not enable devices not explicitly mapped to training attributes (e.g., `a`, `b`, `d`, `f`, `x`, `y`)
- Training sessions may have different requirements than regular meetings
- Ensure all required devices are enabled before confirming readiness

Current observations and environment feedback always override this skill.