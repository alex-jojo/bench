# Meeting Room Conditional Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device configuration for meeting rooms based on booking attributes (breakout_groups, presentation, remote_attendees).

## Possible Strategies
1. Evaluate booking attributes (breakout_groups = true, presentation = true, remote_attendees = true) to determine device requirements.
2. Apply attribute-specific rules from historical data to adjust devices.
3. Confirm readiness when all required devices are on and others are off.

## Retrieved Lessons
- **conditional-device-configuration**: General framework for attribute-based device configuration.
- **multi-select-mr12-r01**: Breakout groups require turning off d and x, turning on f.
- **multi-select-mr12-r15**: Contradictory evidence suggests d must remain on during breakout groups.
- **multi-select-mr12-r20**: Presentation and remote_attendees require a, b, c on; breakout_groups requires f, x, y off.

## Execution Checklist
1. **Assess booking attributes**:
   - breakout_groups = true
   - presentation = true
   - remote_attendees = true
   - training = false
   - large_meeting = false

2. **Apply rules**:
   - **Device a**: Required for presentation (on).
   - **Device b**: Required for remote_attendees (on).
   - **Device d**: Conflicting rules (r01 says off, r15 says on). Current state is on; no action needed.
   - **Device e**: No explicit rule; maintain current state (on).
   - **Devices f, x, y**: Breakout_groups requires them off (initially off; no action needed).
   - **Device c**: Not required (training = false).

3. **Verify completion**:
   - All required devices (a, b, d, e) are on.
   - Non-required devices (f, x, y) are off.
   - Call `ready()` to confirm.

## Cautions
- Conflicting rules for device d during breakout_groups require careful validation.
- No explicit rules for device e; assume it's part of base setup.
- Ensure `ready()` is called only when all target states are achieved.
- Device mappings (a-e) must correspond to physical devices in the room.

Current observations and environment feedback always override this skill.