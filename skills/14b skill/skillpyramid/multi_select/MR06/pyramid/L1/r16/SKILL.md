---
name: multi-select-mr06-r16
description: |
  Provisional Skill for Instance R16 with breakout group configuration
---

# Provisional Skill for Instance R16

## Purpose
Delegate breakout group device configuration when `presentation` and `remote_attendees` are both true, using shared logic for breakout group setup.

## When to Use
When `presentation` is true and `remote_attendees` is true, and `breakout_groups` is also true.

## Inputs / Expected Context
- Booking attributes with `presentation: true`, `remote_attendees: true`, and `breakout_groups: true`
- Initial device state (on-list)
- Policy rules for breakout group device configuration

## Workflow
1. Check if `presentation: true`, `remote_attendees: true`, and `breakout_groups: true` are all true
2. [reuse skill: breakout-group-device-configuration | when: breakout_groups=true | provides: breakout group device state]
3. Confirm that the resulting device state aligns with the breakout group policy for this attribute combination:
   - Devices d and f must be on
   - Device c must be off

## Verification
Confirm that:
- All devices required by the breakout group policy for this attribute combination are on
- All devices prohibited by the breakout group policy for this attribute combination are off
- The configuration aligns with the breakout group policy for (presentation=true, remote_attendees=true)

## Constraints / Guardrails
- This rule only applies when all three attributes (presentation, remote_attendees, breakout_groups) are true
- Cannot be used independently of the breakout-group-device-configuration skill
- Device states must be validated against both the breakout group policy and the original rule

## Output
A device configuration state that satisfies the breakout group requirements for the presentation/remote attendees scenario
