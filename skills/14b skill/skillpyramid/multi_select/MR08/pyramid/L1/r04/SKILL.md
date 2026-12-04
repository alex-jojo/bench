---
name: multi-select-mr08-r04
description: |
  Configure devices for training with breakout groups, delegating device f to shared rule
---

# Provisional Skill with Delegated Breakout Group Setup

## Purpose
Configure devices a, b, d, e, and y based on training and breakout group attributes, delegating device f setup to a shared rule.

## When to Use
When `training` is true and `breakout_groups` is true.

## Inputs / Expected Context
- Observation of `training: true` and `breakout_groups: true` in the booking attributes.

## Workflow
1. Check if `training` is true and `breakout_groups` is true.
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
3. Ensure devices **a, b, d, e** are turned on.
4. Ensure device **y** is turned off.
5. Confirm final on-list contains **a, b, d, e, f** and excludes **y**.

## Verification
- Device **f** must be present in the final on-list when `breakout_groups` is true (via shared rule).
- Devices **a, b, d, e** must be on, and **y** must be off in the final on-list.
- Task success depends on all these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when both `training` and `breakout_groups` are true.
- Depends on shared rule `breakout-groups-device-f-on` for device f management.
- No effect if `training` is false or `breakout_groups` is false.

## Output
Devices **a, b, d, e** are on, and device **y** is off when `training` and `breakout_groups` are both true. Device **f** is managed by the `breakout-groups-device-f-on` shared rule.
