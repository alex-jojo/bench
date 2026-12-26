---
name: multi-select-mr04-r09
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

# Provisional Skill for Room Setup with Breakout Group Handling

## Purpose
Configure devices for a large in-person presentation with breakout group support

## When to Use
When `presentation: true`, `large_meeting: true`, and `remote_attendees: false` in the booking attributes

## Inputs / Expected Context
- Booking attributes with `presentation: true`, `large_meeting: true`, and `remote_attendees: false`
- Current device state with devices a, b, e off and d, x on initially

## Workflow
1. Check if `presentation` is true and `large_meeting` is true
2. If device a, b, or e is off, turn them on using `set_device`
3. If device d or x is on, turn them off using `set_device`
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: enable device f]

## Verification
- Final on-list must contain ["a", "b", "e"] when `presentation: true` and `large_meeting: true`
- Device f must be on when `breakout_groups: true` (via reuse)
- Devices d and x must be off when `presentation: true`

## Constraints / Guardrails
- Only applies to bookings with `presentation: true`, `large_meeting: true`, and `remote_attendees: false`
- Does not handle configurations with `remote_attendees: true` or `breakout_groups: false`
- Device f state is managed exclusively through the reused `breakout-groups-enable-f` skill

## Output
Final room state with ["a", "b", "e"] on and ["d", "x"] off, with device f on if `breakout_groups: true`
