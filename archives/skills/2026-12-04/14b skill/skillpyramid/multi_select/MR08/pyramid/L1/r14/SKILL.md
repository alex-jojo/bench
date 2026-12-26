---
name: multi-select-mr08-r14
description: |
  Provisional Skill with breakout-group dependency and reuse for device f
---

# Breakout-Group-Dependent Provisional Setup

## Purpose
Configure devices c, e, and y based on presentation, remote_attendees, and training attributes, with breakout-group-dependent device f activation via reuse.

## When to Use
When booking attributes include `presentation: true`, `remote_attendees: true`, and `training: true`.

## Inputs / Expected Context
- Observation of `presentation: true`, `remote_attendees: true`, and `training: true`
- Booking attribute `breakout_groups` status

## Workflow
1. Verify `presentation`, `remote_attendees`, and `training` are all true
2. Turn on devices `c` and `e`
3. Turn off device `y`
4. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
5. Confirm final on-list contains `c`, `e`, and `f` (if breakout_groups is true), and excludes `y`

## Verification
- Devices `c` and `e` must be on
- Device `y` must be off
- If `breakout_groups: true`, device `f` must be on
- Task success depends on all conditions being met

## Constraints / Guardrails
- Applies only when `presentation`, `remote_attendees`, and `training` are all true
- Breakout-group check is independent of these attributes
- Does not override other device rules for different attribute combinations

## Output
Devices `c` and `e` are on, `y` is off, and `f` is on if `breakout_groups` is true.
