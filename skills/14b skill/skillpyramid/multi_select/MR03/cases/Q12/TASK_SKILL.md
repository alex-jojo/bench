# Attribute-Based Device Activation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for meetings using a policy-driven rule set that activates devices conditionally based on specific attributes like presentation, remote_attendees, training, large_meeting, and breakout_groups.

## Possible Strategies
Evaluate each device against the five attributes using the unified policy from the "attribute-based-device-activation" skill. Enable devices sequentially based on attribute conditions.

## Retrieved Lessons
- "attribute-based-device-activation" provides the core logic for mapping meeting attributes to device requirements
- "multi-select-mr03-r04" confirms that training sessions with breakout groups require a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), e (Lectern amplification), and f (Shared whiteboard link), but only when remote_attendees is true for d

## Execution Checklist
1. Enable `a` (Main lighting) because `large_meeting=true`
2. Enable `b` (Door occupancy sign) because `large_meeting=true`
3. Enable `c` (Projector) because `presentation=true`
4. Skip `d` (Video conferencing terminal) because `remote_attendees=false`
5. Enable `e` (Lectern amplification) because `presentation=true` and `training=true`
6. Enable `f` (Shared whiteboard link) because `breakout_groups=true` and `training=true`
7. Confirm room readiness by calling `ready()`

## Cautions
- Do not assume device requirements based solely on device name
- Verify attribute combinations against the fixed setup policy
- Ensure no extra devices are enabled beyond the required set
- The video conferencing terminal (d) is only required when remote_attendees=true

Current observations and environment feedback always override this skill.