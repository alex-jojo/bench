---
name: multi-select-mr04-r13
description: |
  Provisional Skill for Instance R13 with Reuse for Breakout Group Device f
---

# Provisional Skill for Instance R13

## Purpose
Configure devices for breakout group scenarios with remote attendee handling

## When to Use
When breakout_groups is true and remote_attendees is false

## Inputs / Expected Context
- Booking attributes with breakout_groups = true and remote_attendees = false
- Current device state showing devices b, y in any state

## Workflow
1. Check if breakout_groups is true in the booking attributes
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f is on]
3. If device b is off, turn it on using set_device("b", true)
4. Confirm device b is on in the updated on-list
5. If device y is on, turn it off using set_device("y", false)
6. Confirm device y is off in the updated on-list

## Verification
- Device f must be in the on-list when breakout_groups is true (via reuse)
- Device b must be in the on-list when breakout_groups is true
- Device y must be off when remote_attendees is false
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when breakout_groups is true and remote_attendees is false
- Device f configuration is delegated to breakout-groups-enable-f
- Other attributes (presentation, training, large_meeting) do not affect this configuration

## Output
Final on-list containing devices a, b, d, f with y disabled
