# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Environment-configuration for meeting rooms based on booking attributes (breakout_groups, presentation, remote_attendees) and device state requirements.

## Possible Strategies
Evaluate device requirements using booking attributes and apply the fixed setup policy to determine target device states. Prioritize rules from historical episodes where attributes align with current booking (breakout_groups=true, presentation=true, remote_attendees=true).

## Retrieved Lessons
- **room-configuration-policy**: Abstract schema for attribute-driven device state rules (e.g., breakout_groups=true requires a and b; presentation=true requires a; remote_attendees=true requires d).
- **multi-select-mr05-r16**: When presentation and remote_attendees are true, devices a, b, c, d must be on (f must be off).
- **multi-select-mr05-r01**: Breakout groups require a and b (but may overlap with other rules).
- **multi-select-mr05-r17**: Presentation=true requires a; remote_attendees=true requires d.

## Execution Checklist
1. **Analyze booking attributes**: breakout_groups=true, presentation=true, remote_attendees=true.
2. **Determine target device states**:
   - a: On (required by breakout_groups, presentation, remote_attendees).
   - b: On (required by breakout_groups, presentation).
   - c: On (required by presentation in r16).
   - d: On (required by remote_attendees in r17).
   - f: Off (turned off in r16 when remote_attendees=true).
   - Other devices (e, x): Off (no evidence they are required).
3. **Adjust devices**:
   - If f is on (as in initial observation), turn it off using `set_device(f, false)`.
   - Ensure no other devices are on that shouldn't be (e.g., e, x).
4. **Confirm configuration**: Call `ready()` when all required devices (a, b, c, d) are on and all others are off.

## Cautions
- Device-specific policy rules are inferred from limited historical data; conflicts may arise with untested attribute combinations.
- Avoid overwriting initially correct device states (e.g., if a device is already on and should remain on).
- Single-episode rules (e.g., r01, r16) may not generalize to all attribute combinations; prioritize rules with the most direct alignment to current booking attributes.

Current observations and environment feedback always override this skill.