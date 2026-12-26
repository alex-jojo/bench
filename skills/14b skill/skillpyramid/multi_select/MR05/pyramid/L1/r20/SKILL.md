---
name: multi-select-mr05-r20
description: |
  Provisional Skill for Instance R20 with shared lighting/occupancy logic
---

# Provisional Skill for Instance R20

## Purpose
Provisional device selection for training sessions with remote attendees and breakout groups, incorporating shared lighting/occupancy logic for large meetings

## When to Use
Triggered when:
- `training = true`
- `remote_attendees = true`
- `breakout_groups = true`
- Optionally, when `large_meeting = true` (triggers shared lighting/occupancy logic)

## Inputs / Expected Context
- Observation of `training = true`, `remote_attendees = true`, and `breakout_groups = true`
- Optional observation of `large_meeting = true` (enables shared lighting/occupancy devices)
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: baseline lighting/occupancy setup]
2. Enable device `d` (Video conferencing terminal) when `remote_attendees = true` (reward=1)
3. Enable device `e` (Lectern amplification) for `training` sessions (reward=1)
4. Enable device `f` (Shared whiteboard link) when `breakout_groups = true` (reward=1)
5. Confirm devices `d`, `e`, `f` are on the list before submitting readiness

## Verification
- Devices `d`, `e`, `f` must be present in the final on-list
- If `large_meeting = true`, devices `a` and `b` must also be present
- No reward is given for enabling `c` (Projector) or `x` (Background music)
- Task success requires exactly the required devices without over-inclusion

## Constraints / Guardrails
- Only applies to training sessions with remote attendees and breakout groups
- Uses shared lighting/occupancy logic only when `large_meeting = true`
- Excludes `c` (Projector) and `x` (Background music) as they were not rewarded in testing
- Cannot be used as a standalone solution for meetings with other specific requirements

## Output
Devices `d`, `e`, `f` enabled and included in the final on-list (plus `a` and `b` if `large_meeting = true`)
