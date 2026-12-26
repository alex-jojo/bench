---
name: multi-select-mr09-r05
description: |
  Provisional Skill for Instance R05 with Reused Breakout Group Logic
---

# Provisional Skill for Instance R05

## Purpose
Apply breakout group configuration for devices a, b, d, x and handle device c based on booking attributes.

## When to Use
Triggered when `breakout_groups` is true in the booking attributes, and `remote_attendees` and `large_meeting` are also true.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `breakout_groups`, `remote_attendees`, `large_meeting`

## Workflow
1. Check if `breakout_groups` is true.
2. If true, [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device setup]
3. Additionally, ensure device `c` is off (observed correction in R05).
4. Confirm devices `d` and `f` are on (observed correction in R05).
5. Use `ready()` to finalize when all adjustments are complete.

## Verification
- Devices a and b are on (via reused skill).
- Devices d and x are off (via reused skill).
- Device c is off (explicit check).
- Devices d and f are on (explicit check).
- Task success confirms configuration validity.

## Constraints / Guardrails
- Reused breakout group logic only applies when `breakout_groups` is explicitly true.
- Additional checks for device c and f are specific to this instance's observed corrections.
- Does not account for interactions with other attributes like `training` (handled by other skills).

## Output
Devices a and b on, d and x off (via reuse), device c off, device f on, with room marked as ready.
