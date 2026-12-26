---
name: multi-select-mr04-r07
description: |
  Configure devices for training with breakout groups
---

# Training with Breakout Group Setup

## Purpose
Ensure devices a, b, d are on and e is off during training sessions with breakout groups, while delegating breakout group-specific device f activation to a shared capability

## When to Use
When booking attributes include `training: true` and `breakout_groups: true`

## Inputs / Expected Context
- Observation of `training: true` and `breakout_groups: true`
- Current device state showing devices a, b, d, e, f in any state

## Workflow
1. Check if `training: true` and `breakout_groups: true` in booking attributes
2. Turn on devices a, b, and d using set_device() if not already on
3. Turn off device e using set_device() if not already off
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: device f activation]
5. Confirm final on-list contains a, b, d, f and excludes e

## Verification
- Devices a, b, d must be on and e must be off
- Device f must be on via breakout-groups-enable-f skill execution
- No other device state changes are required for this configuration

## Constraints / Guardrails
- Only applies to bookings with both `training: true` and `breakout_groups: true`
- Device f activation is delegated to breakout-groups-enable-f skill
- Other attributes (presentation, remote_attendees, large_meeting) are not considered in this configuration

## Output
Final on-list must contain devices a, b, d, f and exclude e, with device f activation confirmed through reuse of breakout-groups-enable-f
