# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to the venue's fixed setup policy, which maps booking attributes (presentation, breakout_groups, training, large_meeting) to specific device requirements.

## Possible Strategies
1. Use the `device-enablement-attributes` policy to determine required devices based on booking attributes
2. Enable each required device sequentially using enable_device()
3. Confirm room readiness with ready() when all required devices are enabled

## Retrieved Lessons
- **device-enablement-attributes**: Provides base logic for device selection based on booking attributes:
  - presentation → enable `c` (Projector)
  - breakout_groups → enable `f` (Shared whiteboard link)
  - large_meeting → enable `a` (Main lighting) and `b` (Door occupancy sign)
  - training → enable `e` (Lectern amplification)
- **multi-select-mr06-r16**: Confirms training with breakout groups requires `c` and `f`
- **multi-select-mr06-r18**: Emphasizes strict adherence to atomic device enablement rules

## Execution Checklist
1. Check current booking attributes: presentation=true, breakout_groups=true, training=true, large_meeting=true, remote_attendees=false
2. Enable devices based on policy:
   - Enable `a` (Main lighting) for large_meeting
   - Enable `b` (Door occupancy sign) for large_meeting
   - Enable `c` (Projector) for presentation
   - Enable `e` (Lectern amplification) for training
   - Enable `f` (Shared whiteboard link) for breakout_groups
3. Verify on-list contains exactly `a`, `b`, `c`, `e`, `f`
4. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based on name similarity (e.g., "amplification" ≠ training requirement)
- Follow device-enablement-attributes policy strictly: only enable devices explicitly required by attributes
- Verify all attributes (presentation, breakout_groups, training, large_meeting) when selecting devices
- Avoid enabling devices not explicitly required by the policy (e.g., `d` for video conferencing when remote_attendees=false)

Current observations and environment feedback always override this skill.