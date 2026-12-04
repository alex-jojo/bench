---
name: breakout-groups-activate-a-b
description: |
  Ensure devices a and b are on when breakout groups are enabled.
---

# Breakout Group Device Activation

## Purpose
Enable devices **a** and **b** whenever `breakout_groups` is **true**, regardless of other booking attributes.

## When to Use
- When `breakout_groups` is explicitly set to **true** in the booking attributes.

## Inputs / Expected Context
- Observation of `breakout_groups: true` in the current booking.

## Workflow
[reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensure devices a and b are on]
1. Confirm `breakout_groups` is true via the booking observation.
2. Execute the reused skill to activate devices **a** and **b**.

## Verification
- Confirm that both **a** and **b** are in the `on` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `breakout_groups` is true. Other attributes (e.g., `training`, `large_meeting`) are not considered here.
- Does not address other devices (e.g., **d**, **x**, **y**) which may have independent requirements.

## Output
- Devices **a** and **b** are on, satisfying the breakout group configuration requirement.
