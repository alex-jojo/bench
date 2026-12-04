---
name: multi-select-mr09-r03
description: |
  Provisional Skill for Room Setup with Breakout Group Reuse
---

# Provisional Skill for Room Setup with Breakout Group Reuse

## Purpose
Ensure devices f and y remain on when presentation and training are true, with conditional breakout group configuration reuse.

## When to Use
Triggered when `presentation` and `training` are both **true** in the booking attributes.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `training`, and `breakout_groups`

## Workflow
1. Check if `presentation` and `training` are both **true**.
2. If true, ensure devices **f** and **y** remain **on**.
3. Check if `breakout_groups` is **true** in the booking.
4. If true, [reuse skill: breakout-groups-configuration | when: breakout_groups is true | provides: configure devices a, b, d, x]

## Verification
- Confirm devices **f** and **y** are on when `presentation` and `training` are true.
- Use `ready()` to finalize configuration after all adjustments, including breakout group device states if applicable.

## Constraints / Guardrails
- This rule applies only when both `presentation` and `training` are **true**.
- Breakout group configuration is delegated to `breakout-groups-configuration` when `breakout_groups` is true.
- Does not account for interactions with `remote_attendees`, `large_meeting`, or other attributes beyond `presentation`, `training`, and `breakout_groups`.

## Output
- Devices **f** and **y** are on when `presentation` and `training` are true.
- Breakout group devices (a, b, d, x) are configured according to `breakout-groups-configuration` when `breakout_groups` is true.
- Room marked as ready when all adjustments are complete.
