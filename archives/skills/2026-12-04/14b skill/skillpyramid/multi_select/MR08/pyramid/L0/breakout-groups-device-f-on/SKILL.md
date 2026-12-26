---
name: breakout-groups-device-f-on
description: |
  Ensure device f is turned on when breakout_groups is true.
---

# Breakout Groups Device F On

## Purpose
Delegate to the shared atomic operation of ensuring device f is on when breakout groups are required.

## When to Use
When the `breakout_groups` attribute is true in the booking.

## Inputs / Expected Context
- Observation of `breakout_groups: true` in the booking attributes.

## Workflow
1. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: ensure device f is on]

## Verification
- Device `f` must be present in the final on-list when `breakout_groups` is true.

## Constraints / Guardrails
- This rule applies **only** when `breakout_groups` is true.
- No effect if `breakout_groups` is false.
- Does not override other device rules for other attributes.

## Output
Device `f` is on when `breakout_groups` is true.
