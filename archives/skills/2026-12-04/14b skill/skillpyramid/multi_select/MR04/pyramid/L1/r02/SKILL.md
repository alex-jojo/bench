---
name: multi-select-mr04-r02
description: |
  Breakout Group Setup with Training and Device Adjustments
---

# Breakout Group Setup with Training and Device Adjustments

## Purpose
Configure room devices for breakout groups with training sessions, including remote attendee considerations and additional device adjustments

## When to Use
When booking attributes include `breakout_groups`=true, `training`=true, and `remote_attendees`=true

## Inputs / Expected Context
- Observation of `breakout_groups`=true, `training`=true, `remote_attendees`=true
- Current device state with devices a, x, and f in any state

## Workflow
1. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: device f on]
2. Turn off device **a** (initially on) using set_device("a", false)
3. Turn off device **x** (initially on) using set_device("x", false)
4. Confirm final state includes devices **b, d, f** on and **a, x** off
5. Call `ready()` to finalize configuration

## Verification
- Device **f** must be on (via reuse reference)
- Devices **a** and **x** must be off
- Final on-list must contain **b, d, f**
- Task success requires all devices to match target state

## Constraints / Guardrails
- This skill requires additional device adjustments beyond breakout group configuration
- Task failure may indicate missing requirements for `training`=true or `remote_attendees`=true
- The reuse reference only handles device f configuration

## Output
Final room state with devices **b, d, f** on and **a, x** off, ready for breakout groups with training and remote attendees
