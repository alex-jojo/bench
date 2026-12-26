---
name: multi-select-mr05-r18
description: |
  Provisional Skill for Training Sessions with Presentations (with shared lighting/occupancy logic)
---

# Provisional Skill for Training Sessions with Presentations

## Purpose
Provisional handling of device requirements for training sessions with presentations, delegating core lighting/occupancy to shared logic when `large_meeting = true`.

## When to Use
Triggered when `training = true`, `presentation = true`, and `remote_attendees = false`, with optional override for `large_meeting = true`.

## Inputs / Expected Context
- Observation of `training = true`, `presentation = true`, `remote_attendees = false`
- Optional observation of `large_meeting = true` (triggers shared lighting/occupancy logic)

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: core lighting/occupancy devices]
2. Enable device `c` (Projector) for presentations (reward +1 when enabled)
3. Enable device `e` (Lectern amplification) for training sessions (reward +1 when enabled)
4. Confirm devices are on the list before proceeding to ready()

## Verification
- Devices `a` and `b` must be present if `large_meeting = true`
- Devices `c` and `e` must be present (reward +1 for each)
- Devices `d` and `f` must be absent (no reward for enabling)
- Final on-list must contain exactly required devices

## Constraints / Guardrails
- Only applies when `training = true`, `presentation = true`, and `remote_attendees = false`
- Delegates lighting/occupancy to shared skill only when `large_meeting = true`
- Cannot be used as standalone solution for meetings with other specific requirements

## Output
Devices `a`, `b` (if `large_meeting = true`), `c`, and `e` enabled and included in the final on-list
