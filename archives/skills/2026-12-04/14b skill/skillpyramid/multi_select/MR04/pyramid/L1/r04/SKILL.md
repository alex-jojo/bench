---
name: multi-select-mr04-r04
description: |
  Provisional Skill for Room Setup with Reused Breakout Group Handling
---

# Provisional Skill for Room Setup with Reused Breakout Group Handling

## Purpose
Configure devices for training sessions with large groups requiring breakout groups, reusing breakout group device handling logic

## When to Use
When `training` is true, `large_meeting` is true, and `breakout_groups` is true

## Inputs / Expected Context
- Booking attributes with `training = true`, `large_meeting = true`, and `breakout_groups = true`
- Current device state with devices a, b, d, y in any state
- Reuse capability for breakout group device handling

## Workflow
1. Check if `training` is true, `large_meeting` is true, and `breakout_groups` is true in the booking attributes
2. If `breakout_groups` is true, [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: enable device f]
3. Turn on devices **a**, **b**, and **d** using `set_device` if they are not already on
4. Turn off device **y** using `set_device("y", false)` if it is on
5. Confirm the final `on-list` matches the target state with **a**, **b**, **d** on and **y** off

## Verification
- Device **f** must be on when `breakout_groups` is true (handled via reuse)
- Devices **a**, **b**, **d** must be on, and device **y** must be off in the final `on-list` when `training`, `large_meeting`, and `breakout_groups` are all true
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when `training`, `large_meeting`, and `breakout_groups` are all true
- Device **f** state is managed by the reused skill `breakout-groups-enable-f` and should not be explicitly controlled here
- Other attributes (presentation, remote_attendees) do not affect this specific requirement

## Output
Device configuration with **a**, **b**, **d** on and **y** off, and device **f** state managed through reused breakout group handling capability
