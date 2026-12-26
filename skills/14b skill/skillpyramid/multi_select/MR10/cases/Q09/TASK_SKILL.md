# Meeting Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large training sessions (large_meeting = true, training = true) with no remote attendees or breakout groups, following historical patterns and explicit policy rules.

## Possible Strategies
1. Use retrieved skill patterns to identify required devices based on large_meeting and training attributes
2. Enable devices sequentially while verifying against policy constraints
3. Confirm room readiness with final ready() call

## Retrieved Lessons
- **multi-select-mr10-r08** establishes that for training sessions with large_meeting = true, enable Main lighting (a) and Door occupancy sign (b). When training = true and remote_attendees = false, enable Video conferencing terminal (d) per explicit rule.
- **multi-select-mr10-r14** confirms Main lighting (a) and Door occupancy sign (b) are required for large_meeting = true, regardless of other attributes.
- **multi-select-mr10-r15** shows that training sessions may require Lectern amplification (e) when remote_attendees = true, but this condition is false here.

## Execution Checklist
1. Enable device **a (Main lighting)** for large_meeting = true
2. Enable device **b (Door occupancy sign)** for large_meeting = true
3. Enable device **d (Video conferencing terminal)** per training-specific rule when remote_attendees = false
4. Verify no other devices are required (e.g., projector c, whiteboard f, etc.)
5. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based on names alone (e.g., video conferencing terminal may be required even without remote attendees)
- Verify against policy that attributes may determine requirements differently than expected
- Breakout_groups = false means no additional devices are needed for that purpose
- Do not enable devices not explicitly required by the current attribute set (e.g., e, f, x, y)

Current observations and environment feedback always override this skill.