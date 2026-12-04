---
name: multi-select-mr08-r15
description: |
  Ensure device f is on for breakout groups using shared logic
---

# Breakout Groups Device F On (Contextual Rule)

## Purpose
Leverage the shared atomic capability to enforce device f activation when breakout groups are required.

## When to Use
When the `breakout_groups` attribute is true in the booking context.

## Inputs / Expected Context
- Observation of `breakout_groups: true` in the booking attributes.
- Access to the `breakout-groups-device-f-on` skill for device state management.

## Workflow
1. Check if `breakout_groups` is true in the current booking.
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f turned on]
3. Confirm task success depends on device `f` being on when `breakout_groups` is true.

## Verification
- The reuse of `breakout-groups-device-f-on` ensures device `f` is present in the final on-list when `breakout_groups` is true.
- Task success depends on this condition being met.

## Constraints / Guardrails
- This rule applies **only** when `breakout_groups` is true.
- Delegates to `breakout-groups-device-f-on` for device state management.
- Does not override other device rules for other attributes.
- No effect if `breakout_groups` is false.

## Output
Device `f` is on when `breakout_groups` is true.
