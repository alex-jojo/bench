---
name: multi-select-mr05-r08
description: |
  Provisional Skill for Instance R08 with shared lighting/occupancy logic
---

# Provisional Skill for Instance R08

## Purpose
Provision devices for training sessions with presentation and remote attendees, delegating core lighting/occupancy setup to a shared skill

## When to Use
Triggered when:
- `training = true`
- `presentation = true`
- `remote_attendees = true`
- `large_meeting = false`
- `breakout_groups = false`

## Inputs / Expected Context
- Observation of `training = true`, `presentation = true`, `remote_attendees = true`
- No override for lighting/occupancy requirements
- `large_meeting = false` (shared part not applicable)

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: Core lighting/occupancy setup]
2. Enable device `c` (Projector)
3. Enable device `d` (Video conferencing terminal)
4. Enable device `e` (Lectern amplification)
5. Confirm all required devices are on the list

## Verification
- Devices `c`, `d`, and `e` must be present in the final on-list
- Devices `a` and `b` are not required in this scenario but are conditionally available via shared skill
- Final reward of 5 points confirms all required devices were enabled

## Constraints / Guardrails
- Only applies to the specific attribute combination observed in R08
- Shared lighting/occupancy logic only activates when `large_meeting = true`
- Cannot be used for large meetings or breakout groups

## Output
Devices `c` (Projector), `d` (Video conferencing terminal), and `e` (Lectern amplification) enabled and included in the final on-list
