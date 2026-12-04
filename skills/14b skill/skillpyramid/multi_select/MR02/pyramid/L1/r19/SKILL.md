---
name: multi-select-mr02-r19
description: |
  Extend breakout-group control with training-specific device requirements
---

# Training Breakout Group Setup

## Purpose
Enforce breakout-group device control (a and b on, others off) when `breakout_groups` is true, then add training-specific requirements for device **x**.

## When to Use
When `training`:true and `breakout_groups`:true in booking attributes.

## Inputs / Expected Context
- Observation of `training`:true and `breakout_groups`:true
- Current device states from initial observation

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups:true | provides: core breakout group setup]
2. After ensuring only **a** and **b** are on, turn on device **x** if not already on
3. Confirm final on-list includes **a**, **b**, and **x** using `ready()` call

## Verification
- Final on-list must be exactly `["a", "b", "x"]`
- `ready()` call must succeed after all steps
- Breakout-group control must be completed before adding training-specific device **x**

## Constraints / Guardrails
- Only applies when both `training`:true and `breakout_groups`:true
- Requires successful completion of breakout-group-device-control before proceeding
- Conflicts with other attributes (e.g., `large_meeting`) are resolved by higher-level skills

## Output
- Devices **a**, **b**, and **x** are on
- All other devices are off
- The room is marked as ready (`ready()` call succeeds)
