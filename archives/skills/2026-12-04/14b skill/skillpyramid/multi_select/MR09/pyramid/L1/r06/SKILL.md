---
name: multi-select-mr09-r06
description: |
  Provisional Skill for Instance R06 with breakout groups reuse
---

# Provisional Skill for Instance R06

## Purpose
Handle device configuration for training sessions with breakout groups, leveraging shared breakout group logic.

## When to Use
Triggered when `training = true` and `breakout_groups = true` in booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `training`, `breakout_groups`

## Workflow
1. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: configure a,b,d,x]
2. If `training` is true:
   - Ensure device `c` is turned off (explicitly confirmed by reward in step 1)
3. Verify all required devices are in correct state using `ready()`

## Verification
- Devices a and b must be on (via reuse reference)
- Devices d and x must be off (via reuse reference)
- Device c must be off when `training = true`
- Confirm with `ready()` when all conditions are met

## Constraints / Guardrails
- Only applies when both `training = true` and `breakout_groups = true`
- Device `x` state depends on breakout-groups-configuration (may require further validation)
- Device `c` state is explicitly managed separately from breakout group logic

## Output
Devices a and b on, d and x off (via reuse), device c off (when training=true), room marked as ready
