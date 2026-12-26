# Meeting Room Device Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting session using attribute-based rules derived from historical data and explicit policy.

## Possible Strategies
1. Evaluate session attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Apply attribute-specific device activation rules from historical patterns
3. Enable required devices sequentially
4. Confirm readiness with `ready()` when all required devices are enabled

## Retrieved Lessons
- From **device-configuration-attribute-based**: 
  - Large meetings require main lighting (a) and door occupancy sign (b)
  - Do not assume device requirements based on names (e.g., "lighting" ≠ automatic requirement)
- From **multi-select-mr11-r19**: 
  - Training sessions may require additional devices but are not active here
  - Confirmed that e (lectern amplification) and y (decorative lights) are not required for large meetings without presentations

## Execution Checklist
1. Check session attributes: large_meeting=true, others=false
2. Enable device `a` (Main lighting) for large meetings
3. Enable device `b` (Door occupancy sign) for large meetings
4. Confirm no other attributes require additional devices (presentation=false, remote_attendees=false, training=false, breakout_groups=false)
5. Use `ready()` to submit final configuration

## Cautions
- Never enable devices based solely on their names (e.g., "lighting" is only required for large_meeting=true)
- Verify that no other attributes (like training or breakout_groups) are unexpectedly true
- The final on-list must contain exactly `["a", "b"]` for success

Current observations and environment feedback always override this skill.