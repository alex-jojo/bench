---
name: multi-select-mr09-r09
description: |
  Provisional Skill for Booking R09 with Breakout Groups Delegation
---

# Provisional Skill for Booking R09

## Purpose
Apply room setup rules for booking R09, delegating breakout group configuration to a shared atomic skill.

## When to Use
Triggered by bookings with `presentation: true`, `large_meeting: true`, `remote_attendees: false`, and `breakout_groups: false`.

## Inputs / Expected Context
- Current device states (on-list)
- Booking attributes: `presentation`, `large_meeting`, `remote_attendees`, `breakout_groups`

## Workflow
1. Check if `presentation` is true:
   - If true, ensure device `a` is on (delegates to breakout-groups-configuration if needed)
2. Check if `large_meeting` is true:
   - If true, ensure device `c` is on
3. Ensure device `b` remains on (always on)
4. Check if `remote_attendees` is false:
   - If false, ensure device `d` is off
5. Check if `breakout_groups` is false:
   - If false, [reuse skill: breakout-groups-configuration | when: breakout_groups=false | provides: configure a, b, d, x based on breakout_groups state]

## Verification
Confirm final state `["a", "b", "c"]` with:
- `a` on if `presentation` is true
- `c` on if `large_meeting` is true
- `b` always on
- `d` off if `remote_attendees` is false
- `a`, `b`, `d`, and `x` configured via shared skill when `breakout_groups` is false

## Constraints / Guardrails
- Only applies to bookings with specified attribute combination
- Assumes no conflicts with other skills handling `breakout_groups=true`
- Does not account for interactions with `training` attribute

## Output
Devices `a`, `b`, and `c` in target states, with `a`, `b`, `d`, and `x` configured via shared skill when `breakout_groups` is false.
