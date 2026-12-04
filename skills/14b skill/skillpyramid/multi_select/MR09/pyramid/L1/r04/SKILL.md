---
name: multi-select-mr09-r04
description: |
  Provisional Skill for Room Setup with Breakout Groups Delegation
---

# Room Setup with Breakout Groups Delegation

## Purpose
Configure room devices for training sessions requiring breakout groups by delegating to a shared breakout groups configuration.

## When to Use
Triggered when `training` is **true** and `breakout_groups` is **true** in the booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `training`, `breakout_groups`

## Workflow
1. Check if `training` is **true** and `breakout_groups` is **true**.
2. If true, delegate breakout group configuration:
   [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device states]
3. Verify that devices a and b are **on**, and devices d and x are **off** (per breakout groups configuration).
4. Confirm all other devices (e.g., e, f, y) are **off**.
5. Call `ready()` to finalize the configuration.

## Verification
- Devices a and b are **on**.
- Devices d and x are **off**.
- All other devices (e.g., e, f, y) are **off**.
- Room is marked as ready via `ready()`.

## Constraints / Guardrails
- Assumes breakout-groups-configuration correctly handles d and x states.
- Does not account for interactions with other attributes like `large_meeting` (handled by other skills).

## Output
Devices a and b are on, devices d, x, and others are off, with room marked as ready.
