---
name: multi-select-mr09-r12
description: |
  Provisional Skill for Instance R12 with breakout groups reuse
---

# Provisional Skill for Instance R12

## Purpose
Provision the required device configuration when `presentation` and `training` are both true, leveraging breakout group configuration as a reusable sub-component.

## When to Use
Triggered when `presentation` is true and `training` is true, and optionally when `breakout_groups` is true.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `training`, and `breakout_groups`

## Workflow
1. Check if `presentation` is true and `training` is true.
2. If true, apply the following configuration:
   - Set devices a, b, c, d, e to **on**
   - Set devices f, y to **off**
3. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device adjustments]
4. Verify that all required devices are on and others are off.

## Verification
Confirm that devices a, b, c, d, e are on and f, y are off when `presentation` and `training` are true. If `breakout_groups` is true, confirm that the breakout-groups-configuration skill has adjusted devices a and b to on, and devices d and x to off. Use `ready()` to finalize the configuration once all adjustments are made.

## Constraints / Guardrails
- This skill applies only when `presentation` and `training` are both true.
- The breakout group configuration is applied via the [reuse skill: breakout-groups-configuration] only if `breakout_groups` is explicitly true.
- Does not account for interactions with other attributes like `remote_attendees` or `large_meeting` (handled by other skills).

## Output
Devices a, b, c, d, e are on, devices f, y are off, with optional adjustments for breakout groups (a, b on; d, x off) managed via the breakout-groups-configuration skill. The room is marked as ready when all adjustments are complete.
