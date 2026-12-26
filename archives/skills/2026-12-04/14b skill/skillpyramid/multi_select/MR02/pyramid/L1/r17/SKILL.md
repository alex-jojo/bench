---
name: multi-select-mr02-r17
description: |
  Provisional Skill for Room Setup (Instance R17) with breakout-group delegation
---

# Provisional Skill for Room Setup (Instance R17)

## Purpose
Handle room setup when **presentation**, **remote_attendees**, and **large_meeting** are all true, with fallback to breakout-group-specific rules via [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensure a and b are on, others off].

## When to Use
When **presentation**, **remote_attendees**, and **large_meeting** are all true in the booking attributes, regardless of other attributes.

## Inputs / Expected Context
- Observation of **presentation**, **remote_attendees**, and **large_meeting** all true in the booking.
- Current device states from the initial observation.
- Possible presence of `breakout_groups`:true (requires fallback to shared rule).

## Workflow
1. Check if `breakout_groups` is true in the booking attributes.
2. If `breakout_groups` is true:  
   [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensure a and b are on, others off]
3. If `breakout_groups` is false:
   a. Turn on devices **a**, **b**, **c**, **d**, and **e** if not already on.
   b. Confirm all devices are on using `ready()`.

## Verification
- If `breakout_groups` is true: Final on-list must be exactly `["a", "b"]`.
- If `breakout_groups` is false: Final on-list must be `["a", "b", "c", "d", "e"]`.
- The `ready()` call must succeed after configuration.

## Constraints / Guardrails
- This rule applies **only when** **presentation**, **remote_attendees**, and **large_meeting** are all true.
- If `breakout_groups` is true, the breakout-group rule takes precedence over this skill's original logic.
- Conflicts with other attributes (e.g., `training`) are resolved by higher-level skills.

## Output
- If `breakout_groups` is true: Devices **a** and **b** are on, others off; room is ready.
- If `breakout_groups` is false: All devices **a**–**e** are on; room is ready.
