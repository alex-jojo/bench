# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using attribute-driven device state rules.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Compare initial device states with target states based on attributes
3. Execute device state changes one at a time
4. Confirm all devices match target states with ready() call

## Retrieved Lessons
- **room-configuration-policy**: Provides abstract schema for attribute-driven device state rules
- **multi-select-mr05-r08**: When remote_attendees and training are true, devices a and b must be on; device f must be off
- **multi-select-mr05-r09**: When presentation is true, device a must be on; when large_meeting is true, device c must be on; when remote_attendees and breakout_groups are false, devices d and x must be off
- **multi-select-mr05-r16**: When presentation and remote_attendees are true, devices a, b, c, d must be on
- **multi-select-mr05-r17**: When presentation is true, device a must be on; when remote_attendees is true, device d must be on; when breakout_groups is false, device e must be off

## Execution Checklist
1. **Analyze booking attributes**:
   - Current booking has no active flags: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
2. **Determine target device states**:
   - Since all attributes are false, no devices are explicitly required to be on
   - Based on retrieved rules:
     - Device d must be off (from r09 and r17 when remote_attendees and breakout_groups are false)
     - Device e must be off (from r17 when breakout_groups is false)
     - Devices a, b, d, e are currently on but should be off
3. **Execute device state changes**:
   - Turn off device a
   - Turn off device b
   - Turn off device d
   - Turn off device e
4. **Confirm readiness**:
   - Call ready() when all required devices are on (none required) and all other devices are off

## Cautions
- Requires explicit device-attribute mapping not provided in context
- Assumes default off state for unrequired devices
- May need to verify device catalog mappings
- Single example cannot confirm universal rules; validation across multiple bookings is needed

Current observations and environment feedback always override this skill.