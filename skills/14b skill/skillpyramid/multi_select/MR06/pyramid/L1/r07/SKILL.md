---
name: multi-select-mr06-r07
description: |
  Provisional Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Configure room devices for training and large meetings, with breakout group setup delegated to a shared skill when applicable.

## When to Use
When `training: true` and `large_meeting: true`, regardless of other attributes.

## Inputs / Expected Context
- Booking attributes: `training`, `large_meeting`, `breakout_groups`
- Initial device state (on-list)
- Policy rules for device configuration

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device configuration]
2. If `breakout_groups` is false, apply the following rules:
   - Turn on devices **a, b, c, e**
   - Turn off device **y**
   - Devices **d** and **f** are not required and should remain off

## Verification
Confirm that:
- Devices **a, b, c, e** are on (unless breakout_groups is true)
- Device **y** is off (unless breakout_groups is true)
- Devices **d** and **f** are off (unless breakout_groups is true)

## Constraints / Guardrails
- This skill assumes `training: true` and `large_meeting: true` when executed
- Breakout group configuration is handled separately via reuse reference
- Device **y** is explicitly excluded in this configuration

## Output
A device configuration state that satisfies both the training/large meeting requirements and any breakout group requirements if applicable.
