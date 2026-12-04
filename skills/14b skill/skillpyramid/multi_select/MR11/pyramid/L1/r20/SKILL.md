---
name: multi-select-mr11-r20
description: |
  Provisional Skill for Room Setup (Instance R20)
---

# Provisional Skill for Room Setup (Instance R20)

## Purpose
Configure room devices based on booking attributes, delegating breakout group settings to a shared atomic skill.

## When to Use
Triggered when booking attributes include `presentation`, `remote_attendees`, `training`, or `breakout_groups` being true.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `presentation`, `remote_attendees`, `training`, `breakout_groups`, `large_meeting`

## Workflow
1. If `breakout_groups` is true, [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: configure a/b/f on, d/x/y off].
2. If `presentation` and `remote_attendees` are true, ensure devices **a** and **c** are on.
3. If `training` is true, ensure device **f** remains on.
4. Confirm all required devices are in their target states using the `ready()` function.

## Verification
- Devices **a, b, c, f** must be on if conditions apply.
- Devices **d, x, y** must be off if `breakout_groups` is true.
- Final on-list matches the target state defined by active booking attributes.

## Constraints / Guardrails
- Breakout group configuration is strictly delegated to the shared skill.
- Other device adjustments (e.g., **c** for presentation) are handled separately.
- Only applies to observed conditions where `large_meeting` is false.

## Output
- Final on-list containing **a, b, c, f** (as needed) and excluding **d, x, y** (when applicable).
