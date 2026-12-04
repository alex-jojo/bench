---
name: multi-select-mr08-r08
description: |
  Provisional Skill with Breakout Groups Handling
---

# Provisional Skill with Breakout Groups Handling

## Purpose
Provisional rule for turning on devices a and b, and managing device f, when training and remote attendees are true, with breakout groups prioritized.

## When to Use
When `training: true` and `remote_attendees: true`, regardless of `large_meeting`, `presentation`, or `breakout_groups` values.

## Inputs / Expected Context
- Observation of `training: true` and `remote_attendees: true` in the booking attributes.
- Observation of `breakout_groups` status if applicable.

## Workflow
1. Confirm `training: true` and `remote_attendees: true` in the booking.
2. If `breakout_groups: true`, [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on].
3. If `breakout_groups: false`, ensure device `f` is turned off (initially on).
4. Turn devices `a` and `b` on (initially off).
5. Maintain devices `d` and `e` in their initial state if no conflicting conditions apply.

## Verification
- Devices `a` and `b` must be on when `training: true` and `remote_attendees: true`.
- Device `f` must be on if `breakout_groups: true`, or off if `breakout_groups: false`.
- Devices `d` and `e` must remain on if initially on and no conflicting conditions override.
- Task success depends on these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `training: true` and `remote_attendees: true`.
- Device `f` state is overridden by `breakout_groups` condition via reuse reference.
- Does not address `large_meeting`, `presentation`, or other attributes beyond initial scope.
- Provisional: Further testing needed for edge cases or conflicting rules.

## Output
Devices `a` and `b` are on, device `f` is on/off based on `breakout_groups`, and devices `d`/`e` remain on if initially on.
