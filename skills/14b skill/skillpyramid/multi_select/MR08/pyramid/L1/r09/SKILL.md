---
name: multi-select-mr08-r09
description: |
  Provisional Skill for Room Setup (Instance R09) with breakout-group delegation
---

# Provisional Skill for Room Setup (Instance R09)

## Purpose
Configure devices a, b, c, e, and d/x based on `presentation` and `large_meeting` attributes, with breakout-group handling delegated to a shared atomic skill.

## When to Use
When `presentation: true` and `large_meeting: true` in the booking attributes.

## Inputs / Expected Context
- Observation of `presentation: true` and `large_meeting: true`
- Booking attributes with `remote_attendees`, `training`, and `breakout_groups` values

## Workflow
1. Confirm `presentation: true` and `large_meeting: true` in the booking.
2. Turn on devices **a, b, c, e** and turn off devices **d, x**.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: ensures device f is on]
4. Verify final on-list includes a, b, c, e and excludes d, x.

## Verification
- Devices **a, b, c, e** must be on and **d, x** off when `presentation` and `large_meeting` are true.
- Device **f** state is determined by the `breakout-groups-device-f-on` skill (on if `breakout_groups` is true).
- Task success depends on all conditions being met.

## Constraints / Guardrails
- Applies **only** when `presentation` and `large_meeting` are both true.
- Does not override other device rules for different attributes.
- Breakout-group handling is fully delegated to `breakout-groups-device-f-on`.

## Output
Devices a, b, c, e are on; d, x are off. Device f state is managed by `breakout-groups-device-f-on` based on `breakout_groups`.
