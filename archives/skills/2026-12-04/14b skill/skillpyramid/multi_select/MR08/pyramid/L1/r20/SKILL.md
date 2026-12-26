---
name: multi-select-mr08-r20
description: |
  Provisional Skill for Room Setup with Reuse
---

# Provisional Room Setup with Breakout Groups Handling

## Purpose
Configure room devices based on booking attributes, delegating breakout group requirements to a shared atomic skill.

## When to Use
When the booking attributes match: `presentation: true`, `remote_attendees: true`, `training: true`, `breakout_groups: true`, and `large_meeting: false`.

## Inputs / Expected Context
- Booking attributes with the above conditions
- Observation of current device states

## Workflow
1. Check if `presentation`, `remote_attendees`, `training`, `breakout_groups` are all **true** and `large_meeting` is **false**.
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
3. Turn on devices `a`, `c`, `e` (device `b`, `d` are implicitly on per rule).
4. Turn off devices `x` and `y`.
5. Confirm final on-list includes `["a","b","c","d","e","f"]` and off-list includes `["x","y"]`.

## Verification
- Device `f` must be present in the final on-list (ensured by reuse).
- Devices `a`, `c`, `e` must be on; `x`, `y` must be off.
- Task success depends on all conditions being met.

## Constraints / Guardrails
- Only applies to the specific attribute combination in "When to Use".
- Reuse reference ensures `f` is on when `breakout_groups` is true.
- Does not override other device rules for different attribute combinations.

## Output
Final device state: `["a","b","c","d","e","f"]` on, `["x","y"]` off.
