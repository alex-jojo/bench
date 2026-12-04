---
name: multi-select-mr04-r14
description: |
  Provisional Skill for Room Setup (Instance R14) with breakout group delegation
---

# Provisional Skill for Room Setup (Instance R14)

## Purpose
Configure devices for room setup when presentation, remote_attendees, and training are all true, with breakout group support

## When to Use
When booking attributes include presentation: true, remote_attendees: true, and training: true

## Inputs / Expected Context
- Observation of booking attributes: presentation, remote_attendees, training all true
- Current device state showing devices a, c, d, y in any state
- Optional: breakout_groups attribute status

## Workflow
1. Check if presentation, remote_attendees, and training are all true in booking attributes
2. Turn on devices a, c, and d using set_device() calls
3. Turn off device y using set_device() call
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f activation]
5. Confirm final on-list matches ["a", "c", "d"] (with f added if breakout_groups is true)

## Verification
- Devices a, c, d must be on and y must be off
- Device f must be in the on-list when breakout_groups is true (verified through reuse)
- No other device state changes are required for this specific rule

## Constraints / Guardrails
- This rule only applies when presentation, remote_attendees, and training are all true
- Breakout group configuration is delegated to breakout-groups-enable-f
- This capability should be reused in skills that handle similar attribute combinations

## Output
Device state with a, c, d on and y off, with f optionally on if breakout_groups is true as confirmed by final on-list
