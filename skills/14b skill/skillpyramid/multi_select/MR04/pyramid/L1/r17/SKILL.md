---
name: multi-select-mr04-r17
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

# Provisional Skill for Room Setup with Breakout Group Handling

## Purpose
Handle room setup for bookings with presentation, remote attendees, and large meeting attributes, including breakout group device activation via reuse.

## When to Use
- When `presentation`, `remote_attendees`, and `large_meeting` are all true
- When breakout groups are enabled (via reuse reference)

## Inputs / Expected Context
- Booking attributes with `presentation`, `remote_attendees`, and `large_meeting` set to true
- Current device state (on-list) to verify devices **a**, **b**, **d**, and **f**

## Workflow
1. Check if `presentation`, `remote_attendees`, and `large_meeting` are all true in the booking attributes
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f on]
3. If devices **a**, **b**, or **d** are off, turn them on using `set_device("a", true)`, `set_device("b", true)`, and `set_device("d", true)`
4. Confirm devices **a**, **b**, and **d** are on in the updated on-list

## Verification
- Devices **a**, **b**, and **d** must be in the on-list when `presentation`, `remote_attendees`, and `large_meeting` are true
- Device **f** must be in the on-list when `breakout_groups` is true (via [reuse skill: breakout-groups-enable-f])
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when `presentation`, `remote_attendees`, and `large_meeting` are true
- Other attributes (training, breakout_groups) may trigger additional requirements via reuse references
- This capability should be reused in skills that handle breakout group configurations
