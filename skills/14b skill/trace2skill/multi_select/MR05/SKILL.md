# Complete skill directory

## File SKILL.md

---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

## Device Applicability Rules

Apply these attribute-specific rules:
- **Always On**: Devices 'a' (core lighting) and 'b' (power) must remain on regardless of attributes.
- **Breakout Groups (true)**: Enable f (core breakout), y (ancillary breakout), i (secondary display), j (partitioning). Disable d, e, x (non-essential).
- **Large Meeting (true)**: Enable c (camera), h (extra mics). Disable d, e, f (non-essential).
- **Training (true)**: Enable b (screen), d (whiteboard). Disable c (prevent distractions).
- **Presentation (true)**: Enable a (projector), d (audio). Disable b (lighting dimmed).
- **Remote Attendees (true)**: Enable a (display), c (camera), e (video conferencing).
- **Hybrid Rule (presentation + remote_attendees)**: Enable a, b, c for hybrid support.
- **Power-Off Rule (presentation false + remote_attendees false)**: Disable f, x (non-essential power management).

See [references/device-mapping.md](references/device-mapping.md) for detailed device-state tables and [references/applicability-evidence.md](references/applicability-evidence.md) for conditional logic.

## Procedure

### Policy Execution Workflow
1. **Initial Validation**: Check current on-list against booking attributes.
2. **Attribute Evaluation**: Determine required devices using Device Applicability Rules.
3. **Device Configuration**: Use `set_device()` for discrepancies, verifying state after each call.
4. **Sequential Setup**: Enable required devices (a, b always on), disable non-essential ones (e.g., f, x in power-off rule).
5. **Verification**: Cross-check on-list with device-mapping.md and applicability-evidence.md.
6. **Final Check**: Confirm all required devices are on, others off. Call `ready()` only when target state matches.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Device-specific setup rules based on booking attributes
---
# Device Applicability Evidence

## Lighting (device 'b')
- **Off** when: `presentation: true` (dimmed for presentations)
- **On** when: `presentation: false` (standard ambient lighting)

## Projector (device 'a')
- **On** when: `presentation: true` OR (`training: true` AND `presentation: true`)

## Whiteboard (device 'd')
- **On** when: `training: true` OR (`training: true` AND `presentation: true`)

## Microphone (device 'e')
- **On** when: `remote_attendees: true` OR (`training: true` AND `presentation: true`)
- **Off** when: `remote_attendees: false` AND `training: false`

## Camera (device 'c')
- **On** when: `remote_attendees: true` OR `large_meeting: true`
- **Off** when: `remote_attendees: false` AND `large_meeting: false`

## Partitioning System (device 'j')
- **On** when: `breakout_groups: true`
- **Off** when: `breakout_groups: false`

## Power Management (devices 'f', 'x')
- **Off** when: `presentation: false` AND `remote_attendees: false`


## File references/device-mapping.md

---
name: device-mapping
description: Attribute-to-device configuration rules
---
# Device Mapping Policy

## Required Device States by Booking Attribute

| Attribute          | Device | Required State | Notes |
|--------------------|--------|----------------|-------|
| breakout_groups    | f      | ON             | Core breakout system |
| breakout_groups    | y      | ON             | Ancillary breakout system |
| breakout_groups    | i      | ON             | Secondary display |
| breakout_groups    | j      | ON             | Partitioning system |
| large_meeting      | c      | ON             | Camera |
| large_meeting      | h      | ON             | Extra microphones |
| large_meeting      | d      | OFF            | Non-essential |
| large_meeting      | e      | OFF            | Non-essential |
| large_meeting      | f      | OFF            | Non-essential |
| training           | b      | ON             | Additional screen |
| training           | d      | ON             | Interactive whiteboard |
| presentation       | a      | ON             | Projector |
| presentation       | d      | ON             | Audio system |
| presentation       | b      | OFF            | Lighting dimmed |
| remote_attendees   | a      | ON             | Display |
| remote_attendees   | c      | ON             | Camera |
| remote_attendees   | e      | ON             | Video conferencing |
| hybrid (presentation + remote_attendees) | a, b, c | ON | Hybrid meeting support |
| power-off (presentation false + remote_attendees false) | f, x | OFF | Non-essential power management |


