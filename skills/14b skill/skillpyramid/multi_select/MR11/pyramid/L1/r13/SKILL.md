---
name: multi-select-mr11-r13
description: |
  Room setup for breakout groups and presentation requirements
---

# Room Setup for Breakout Groups and Presentation

## Purpose
Configure room devices for breakout groups and ensure presentation devices remain active when required, delegating breakout group device configuration to a shared skill.

## When to Use
Triggered when booking attributes include `breakout_groups: true` and/or `presentation: true`.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `breakout_groups`, `presentation`, `training`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device states]
2. If `presentation` is true, ensure device **a** is on (override any conflicting state).
3. Verify all required device states match the target configuration.

## Verification
- Devices **a**, **b**, and **f** must be on (with **a** specifically required for `presentation: true`).
- Devices **d**, **x**, and **y** must be off.
- Device **c** state is determined by other attributes (e.g., `training`) not handled here.

## Constraints / Guardrails
- This skill only handles breakout group configuration and presentation device **a**.
- Other attributes like `training` require separate device adjustments.
- Device **c** state is not governed by this skill.

## Output
- Final on-list containing **a**, **b**, **f** (and possibly **c** from other rules) with **d**, **x**, **y** excluded.
