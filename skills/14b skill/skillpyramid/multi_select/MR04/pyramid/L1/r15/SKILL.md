---
name: multi-select-mr04-r15
description: |
  Provisional Skill for Room Setup with Reuse
---

# Provisional Room Setup for Specific Booking Attributes

## Purpose
Configure room devices for bookings with presentation, training, large meetings, no remote attendees, and no breakout groups

## When to Use
When booking attributes match:
- presentation: true
- training: true
- large_meeting: true
- remote_attendees: false
- breakout_groups: false

## Inputs / Expected Context
- Booking observation with the above attributes
- Current device state showing devices a, b, e, x in any state

## Workflow
1. Confirm booking attributes match required conditions
2. Turn on devices `a`, `b`, and `e` using set_device
3. Turn off device `x` using set_device
4. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: ensure device f is on]
5. Verify final on-list contains `a`, `b`, `d`, `e`, `f` (note: f state managed by reuse skill when applicable)

## Verification
- Devices `a`, `b`, and `e` must be on
- Device `x` must be off
- Device `f` must be on if `breakout_groups` is true (managed by reuse skill)
- Task success depends on all required devices being in correct state

## Constraints / Guardrails
- Only applies to bookings with specific attribute combination
- Does not handle `breakout_groups: true` scenarios (delegated to reuse skill)
- Final on-list may include `f` based on breakout_groups status

## Output
Room configuration with devices `a`, `b`, `e` on and `x` off, with device `f` state managed by breakout-groups-enable-f when applicable
