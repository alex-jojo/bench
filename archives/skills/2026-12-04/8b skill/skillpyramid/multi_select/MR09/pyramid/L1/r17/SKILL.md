---
name: multi-select-mr09-r17
description: |
  Manages device states for standard meeting configurations with breakout group handling
---

## Purpose
Manages device states for standard meeting configurations while handling breakout group requirements.

## When to Use
- `presentation` is true
- `remote_attendees` is true
- `large_meeting` is true
- `training` is false
- `breakout_groups` is true (handled via reuse)

## Inputs / Expected Context
- Booking observation with `presentation: true`, `remote_attendees: true`, `large_meeting: true`, `training: false`, and `breakout_groups: true` (handled via reuse)
- Initial device state of all relevant devices

## Workflow
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]
2. Check if `presentation` is true, `remote_attendees` is true, `large_meeting` is true, and `training` is false
3. If conditions met, ensure devices `a`, `b`, `c`, and `d` are on
4. Ensure device `e` is off
5. Verify devices `b` and `c` remain on if already correct

## Verification
- Confirm devices `a`, `b`, `c`, and `d` are on
- Confirm device `e` is off
- Verify device `x` is off if `breakout_groups` is true

## Constraints / Guardrails
- Only applies when `presentation`, `remote_attendees`, `large_meeting` are true and `training` is false
- `breakout_groups` handling delegated to specialized skill
- Assumes all referenced devices are in the catalog

## Output
- Devices `a`, `b`, `c`, `d` are on
- Device `e` is off
- Device `x` is off if `breakout_groups` is true
