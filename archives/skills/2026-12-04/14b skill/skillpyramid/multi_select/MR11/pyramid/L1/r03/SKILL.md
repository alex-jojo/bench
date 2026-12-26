---
name: multi-select-mr11-r03
description: |
  Handle training sessions with breakout groups by reusing breakout group device configuration
---

# Training with Breakout Groups Setup

## Purpose
Configure room devices for training sessions that require breakout groups by reusing the breakout group configuration and addressing training-specific requirements.

## When to Use
Triggered when both `training: true` and `breakout_groups: true` in the booking attributes.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `training: true` and `breakout_groups: true`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device setup]
2. Check if device **e** requires special handling (status: unresolved, requires further data)
3. Verify device **f** remains on as required by breakout group configuration

## Verification
- Devices **a**, **b**, and **f** must be on (handled by breakout-group-device-configuration)
- Devices **d**, **x**, and **y** must be off (handled by breakout-group-device-configuration)
- Device **e** status remains unresolved and requires additional observation
- Task success depends on all required devices being in correct state

## Constraints / Guardrails
- Only applies when both `training` and `breakout_groups` are true
- Device **e** status is currently undetermined and may require separate handling
- Task failure may result from unresolved device **e** configuration

## Output
- Final on-list containing **a**, **b**, **f** and excluding **d**, **x**, **y**
- Device **e** status remains as per last observation (unresolved)
