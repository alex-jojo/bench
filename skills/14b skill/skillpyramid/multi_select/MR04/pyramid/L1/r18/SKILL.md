---
name: multi-select-mr04-r18
description: |
  Provisional Skill for Instance R18 with breakout group integration
---

# Provisional Skill for Instance R18

## Purpose
Ensure devices a, b, and c are on when `remote_attendees` and `large_meeting` are true, and delegate breakout group device management to a shared capability

## When to Use
When `remote_attendees` is true and `large_meeting` is true

## Inputs / Expected Context
- Observation of `remote_attendees` and `large_meeting` attributes set to true
- Current device state showing devices a, b, and c in any state
- Potential presence of `breakout_groups` attribute (if true, device f must also be on)

## Workflow
1. Check if `remote_attendees` is true and `large_meeting` is true in the booking attributes
2. If device a is off, turn it on using set_device("a", true)
3. If device b is off, turn it on using set_device("b", true)
4. Confirm device c is on in the updated on-list (if off, this configuration is invalid)
5. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f activation]

## Verification
- Devices a, b, and c must be in the on-list when `remote_attendees` and `large_meeting` are true
- Device f must be in the on-list when `breakout_groups` is true (via reuse reference)
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when `remote_attendees` and `large_meeting` are true
- Device c must remain on in this configuration (turning it off causes task failure)
- Breakout group device management is delegated to the shared capability `breakout-groups-enable-f`

## Output
Devices a, b, and c must be on when `remote_attendees` and `large_meeting` are true, with device f activated if `breakout_groups` is true
