---
name: multi-select-mr04-r16
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

# Provisional Skill for Room Setup with Breakout Group Handling

## Purpose
Configure room devices for scenarios with presentation and remote attendees, incorporating breakout group requirements via reuse

## When to Use
When `presentation` is true and `remote_attendees` is true, with optional breakout group configuration

## Inputs / Expected Context
- Booking attributes with `presentation=true` and `remote_attendees=true`
- Current device state showing devices a, b, c, d, f, x in any state
- Observation of `breakout_groups` attribute (true or false)

## Workflow
1. Confirm `presentation` is true and `remote_attendees` is true
2. Check if `breakout_groups` is true in the booking attributes
3. If `breakout_groups` is true, [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f must be on]
4. Turn on devices **a, b, c, d** using `set_device` if they are not already on
5. Turn off devices **x** using `set_device` if they are not already off
6. Verify the final `on-list` matches ["a", "b", "c", "d"] (device f state is managed by the reused skill)

## Verification
- Device **f** must be on if `breakout_groups` is true (via reuse reference)
- Devices **a, b, c, d** must be on, and **x** must be off when `presentation` and `remote_attendees` are true
- The reuse reference ensures consistent breakout group device configuration

## Constraints / Guardrails
- This rule only applies when `presentation` and `remote_attendees` are true
- Device **f** state is exclusively managed by the reused skill when `breakout_groups` is true
- Other attributes (training, large_meeting) are not considered in this rule

## Output
Devices **a, b, c, d** must be on and **x** must be off, with **f** state determined by breakout group requirements
