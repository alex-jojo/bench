---
name: multi-select-mr09-r07
description: |
  Provisional Skill for Room Setup (Instance R07) with breakout-groups delegation
---

# Provisional Skill for Room Setup (Instance R07)

## Purpose
Configure devices for room setup when `training` and `presentation` are both true, with conditional delegation for breakout groups.

## When to Use
Triggered when `training: true` and `presentation: true` in booking attributes, with optional delegation to breakout-groups-configuration if `breakout_groups: true`.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `training`, `presentation`, `breakout_groups`

## Workflow
1. Check if `training` and `presentation` are both true.
2. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device adjustments]
3. If `training` and `presentation` are true:
   - Set devices a, b, c to **on** (earned rewards in steps 1–3)
   - Set device f to **off** (earned reward in step 4)
   - Ensure device y is **off** (no reward for enabling it)
4. Verify all required devices are on and others are off using `ready()`.

## Verification
- Confirm devices a, b, c are on and f, y are off when `training` and `presentation` are true.
- If `breakout_groups` is true, verify devices a, b are on and d, x are off via breakout-groups-configuration.
- Use `ready()` to finalize configuration once all adjustments are made.

## Constraints / Guardrails
- This skill only applies when `training: true` and `presentation: true`.
- Delegates to breakout-groups-configuration when `breakout_groups: true` (handled by separate skill).
- Does not account for interactions with `large_meeting` or `remote_attendees` (handled by other skills).

## Output
Devices a, b, c are on; f and y are off. If `breakout_groups: true`, devices a, b are on and d, x are off. Room marked as ready when all adjustments complete.
