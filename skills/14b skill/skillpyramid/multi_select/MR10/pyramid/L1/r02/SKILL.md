---
name: multi-select-mr10-r02
description: |
  Deactivate device x during breakout groups in training/presentation scenarios
---

# Breakout Group Configuration with X Deactivation

## Purpose
Delegate activation of breakout group devices **a** and **b** to shared logic while deactivating **x** in training/presentation scenarios with large groups

## When to Use
- When booking has: `training=true`, `presentation=true`, `breakout_groups=true`, `remote_attendees=false`, `large_meeting=true`

## Inputs / Expected Context
- Observation of `breakout_groups: true` in booking attributes
- Device **x** may be in any initial state

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups=true | provides: ensure a and b are on]
2. Turn off device **x** if it is on (Step 3 action)

## Verification
- Confirm **a** and **b** are on in final `on-list` (via reused skill)
- Confirm **x** is off in final `on-list`
- Device **d** state remains unresolved (no reward observed)

## Constraints / Guardrails
- Only applies when `breakout_groups=true` with specific attribute combination
- Does not address device **d** state (unresolved in original records)
- Requires explicit `training=true` and `presentation=true` context
- Activation of **a** and **b** is delegated to shared skill

## Output
- Devices **a** and **b** on (via reuse)
- Device **x** off
- Device **d** state preserved from initial observation
