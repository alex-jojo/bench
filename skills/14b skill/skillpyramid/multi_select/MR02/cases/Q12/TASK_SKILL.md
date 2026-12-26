# Meeting Room Device Setup for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with breakout groups, large meetings, and presentations using attribute-based enablement rules.

## Possible Strategies
1. Parse booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Map attributes to required devices using policy rules from retrieved skills
3. Enable devices sequentially based on attribute conditions
4. Confirm readiness with final device list

## Retrieved Lessons
- From multi-select-mr02-r09: Training sessions with breakout groups and large meetings require shared attribute logic for device selection (a, b, e)
- From multi-select-mr02-r13: Training setups with breakout groups necessitate lighting (a) and attribute-based device enables (c, b, f)
- From multi-select-mr02-r16: Large meetings with breakout groups use attribute-based rules for device configuration (a, b)

## Execution Checklist
1. Enable device a (Main lighting) - Required for all training sessions
2. Enable device b (Door occupancy sign) - Required when large_meeting=true
3. Enable device c (Projector) - Required when presentation=true
4. Enable device e (Lectern amplification) - Required when breakout_groups=true
5. Enable device f (Shared whiteboard link) - Required when breakout_groups=true
6. Confirm no other devices (d, x, y) are needed based on current attributes
7. Call ready() after enabling all required devices

## Cautions
- Do not assume device requirements based solely on names; rely strictly on attribute-based policy
- Verify each device against up to two attributes as per rules
- Avoid enabling devices without explicit policy justification
- Ensure no extra devices are enabled beyond a, b, c, e, f

Current observations and environment feedback always override this skill.