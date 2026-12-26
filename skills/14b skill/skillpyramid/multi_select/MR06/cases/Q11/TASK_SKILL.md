# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using atomic rules derived from historical device-enablement-attributes logic.

## Possible Strategies
1. Use device-enablement-attributes atomic rules to map attributes to devices
2. Enable each required device once
3. Confirm room readiness with ready() call

## Retrieved Lessons
- **device-enablement-attributes** provides atomic rules: 
  - remote_attendees → enable d (Video conferencing terminal)
  - presentation → enable c (Projector)
  - breakout_groups → enable f (Shared whiteboard link)
  - large_meeting → enable a (Main lighting) and b (Door occupancy sign)
  - training → enable e (Lectern amplification)
- **multi-select-mr06-r18** confirms training sessions require e (Lectern amplification)
- **multi-select-mr06-r16** validates breakout_groups with training requires c (Projector) and f (Shared whiteboard link)

## Execution Checklist
1. Enable device `a` (Main lighting) for large_meeting
2. Enable device `b` (Door occupancy sign) for large_meeting
3. Enable device `c` (Projector) for presentation
4. Enable device `d` (Video conferencing terminal) for remote_attendees
5. Enable device `e` (Lectern amplification) for training
6. Enable device `f` (Shared whiteboard link) for breakout_groups
7. Confirm on-list contains exactly `a`, `b`, `c`, `d`, `e`, `f`
8. Call ready() when all required devices are enabled

## Cautions
- Do not assume device requirements based solely on device names
- Verify each device against the fixed setup policy
- Ensure exactly the required devices are enabled (no extras or omissions)
- All devices must be enabled before calling ready()
- Device-enablement-attributes rules take precedence over intuitive assumptions

Current observations and environment feedback always override this skill.