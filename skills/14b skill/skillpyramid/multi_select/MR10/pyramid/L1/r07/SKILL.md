---
name: multi-select-mr10-r07
description: |
  Provisional Skill with breakout group delegation using shared activation
---

# Breakout Group Configuration with Training Context

## Purpose
Configure devices for training sessions with breakout groups by delegating breakout device activation to a shared skill and managing training-specific equipment.

## When to Use
- When `training: true` and `breakout_groups: true` in booking attributes

## Inputs / Expected Context
- Observation of `training: true` and `breakout_groups: true`
- Current device states from the booking observation

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups=true | provides: ensure devices a and b are on]
2. Turn on device **d** if not already on
3. Ensure all devices except **a**, **b**, and **d** are turned off

## Verification
- Final on-list must contain **a**, **b**, and **d**
- No other devices should be present in the on-list
- Confirm task success through `ready()` call

## Constraints / Guardrails
- Only applies when both `training` and `breakout_groups` are true
- Requires explicit off-state verification for all non-core devices
- Does not handle device **y** configuration (known failure point)

## Output
- Fully configured room with breakout devices (**a**, **b**) and training-specific device (**d**) active
- All other devices in off state
