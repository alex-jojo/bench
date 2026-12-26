---
name: multi-select-mr02-r10
description: |
  Configure devices for breakout groups with additional presentation and large-meeting requirements
---

# Multi-Select MR02 R10

## Purpose
Apply breakout group device control and extend it with presentation/large-meeting requirements when all three attributes are true.

## When to Use
When `presentation`, `large_meeting`, and `breakout_groups` are all true.

## Inputs / Expected Context
- Observation of `presentation`:true, `large_meeting`:true, `breakout_groups`:true
- Current device states from the initial observation

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensures a and b are on, others off]
2. If `presentation` and `large_meeting` are both true:
   a. Turn on device **c** if not already on
3. Confirm final state with `ready()` call

## Verification
- Final on-list must be exactly `["a", "b", "c"]`
- Devices **d**, **x**, and all others must be off
- The `ready()` call must succeed after configuration

## Constraints / Guardrails
- Only applies when all three attributes (`presentation`, `large_meeting`, `breakout_groups`) are true
- Conflicts with other attributes (e.g., `training`) are resolved by higher-level policies
- Assumes breakout-group-device-control has already handled base requirements

## Output
- Devices **a**, **b**, and **c** are on
- All other devices are off
- The room is marked as ready (`ready()` call succeeds)
