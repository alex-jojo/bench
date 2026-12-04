---
name: multi-select-mr02-r09
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Configure room devices based on presentation, large_meeting, and remote_attendees attributes, with delegation to breakout-group-device-control when breakout_groups is true.

## When to Use
When booking attributes include `presentation: true`, `large_meeting: true`, `remote_attendees: false`, and `breakout_groups: false`. Also when `breakout_groups: true` (via reuse delegation).

## Inputs / Expected Context
- Observation of `presentation: true`, `large_meeting: true`, `remote_attendees: false`, and `breakout_groups: false`
- Current device states from initial observation
- [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: breakout group device configuration]

## Workflow
1. If `breakout_groups` is true, [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: breakout group device configuration] to handle device configuration.
2. If `breakout_groups` is false:
   a. Turn on devices `a`, `b`, `c`, and `e` if not already on (based on `presentation: true` and `large_meeting: true`)
   b. Turn off devices `d` and `x` if not already off (based on `breakout_groups: false` and `remote_attendees: false`)
3. Confirm final state with `ready()` call

## Verification
- When `breakout_groups: true`: Final on-list must be `["a", "b"]` with all other devices off
- When `breakout_groups: false`: Devices `a`, `b`, `c`, `e` must be on; `d`, `x` must be off
- `ready()` call must succeed in both scenarios

## Constraints / Guardrails
- Only applies when `presentation: true`, `large_meeting: true`, and `remote_attendees: false`
- Breakout group handling delegated to breakout-group-device-control when `breakout_groups: true`
- Conflicts with other attributes resolved by higher-level skills

## Output
- Devices `a`, `b`, `c`, `e` on (when applicable)
- Devices `d`, `x` off (when applicable)
- Room marked as ready via successful `ready()` call
