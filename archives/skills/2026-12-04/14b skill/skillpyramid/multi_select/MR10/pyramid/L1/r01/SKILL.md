---
name: multi-select-mr10-r01
description: |
  Breakout Groups Configuration with Reused Activation
---

# Breakout Groups Configuration with Reused Activation

## Purpose
Configure breakout group settings by enabling devices **a** and **b** (via reuse), and disabling devices **d** and **x** when `breakout_groups` is **true** and all other attributes are **false**.

## When to Use
- When `breakout_groups: true` is explicitly set in the booking attributes, and `presentation`, `remote_attendees`, `training`, and `large_meeting` are all **false**.

## Inputs / Expected Context
- Observation of `breakout_groups: true` and all other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) as **false** in the current booking.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: devices a and b are on]
2. Turn off device **d** if it is not already off.
3. Turn off device **x** if it is not already off.

## Verification
- Confirm that devices **a** and **b** are on (via reuse reference) and devices **d** and **x** are off in the final `on-list`.

## Constraints / Guardrails
- Applies **only** when `breakout_groups: true` and all other attributes are **false**.
- Does not address other devices (e.g., **y**) which may have independent requirements.
- Assumes device **d** and **x** must be off under these specific conditions (as evidenced by trajectory **R01**).

## Output
- Devices **a** and **b** are on (via reuse), and devices **d** and **x** are off, satisfying the breakout group configuration requirement under the specified conditions.
