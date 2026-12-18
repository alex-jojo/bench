# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Configuration for meetings with no active flags, determining required devices based on policy guidelines and attribute analysis.

## Possible Strategies
1. Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Cross-reference with device catalog and policy guidelines
3. Enable required devices one at a time
4. Confirm room readiness with final check

## Retrieved Lessons
- Main lighting (a) is always required (from multi-select-mr08-r02)
- Video conferencing terminal (d) is never required when remote_attendees is false (from multi-select-mr08-r02)
- Projector (c), lectern amplification (e), and shared whiteboard link (f) are conditionally required based on their respective attributes
- Background music (x) and decorative lights (y) are explicitly excluded in relevant scenarios

## Execution Checklist
1. Check current attributes: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
2. Enable device `a` (Main lighting) as it is always required
3. Verify no other devices are enabled (since all attributes are false)
4. Call ready() to confirm room readiness

## Cautions
- Avoid enabling devices not explicitly required by attributes or policy
- Do not assume device requirements based on name alone
- Strictly follow policy guidelines even when attributes are inactive
- Ensure no unnecessary devices are included in the final on-list

Current observations and environment feedback always override this skill.