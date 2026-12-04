---
name: multi-select-mr08-r12
description: |
  Provisional Skill for Room Setup (Instance R12) with breakout-group override
---

# Provisional Skill for Room Setup (Instance R12)

## Purpose
Ensure devices a, b, c, d, e are on and f, y are off when presentation and training are both true, with special handling for breakout groups.

## When to Use
When the booking has `presentation: true` and `training: true`.

## Inputs / Expected Context
- Observation of `presentation: true` and `training: true` in the booking attributes.
- Potential presence of `breakout_groups: true` in the booking.

## Workflow
1. Check if `presentation: true` and `training: true` in the booking.
2. If true, ensure devices **a, b, c, d, e** are on and **f, y** are off.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
4. Confirm the final on-list matches the target state.

## Verification
- Devices **a, b, c, d, e** must be on.
- Devices **f, y** must be off **unless** `breakout_groups: true` is active (in which case **f** must be on).
- Task success depends on these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `presentation: true` and `training: true`.
- If `breakout_groups: true`, device **f** is explicitly on (overrides the base rule).
- Does not override other device rules for attributes not mentioned here.

## Output
- Devices **a, b, c, d, e** on.
- Devices **f, y** off (unless `breakout_groups: true`, in which case **f** is on).
