---
name: multi-select-mr10-r20
description: |
  Enables essential devices for large meetings with remote attendees, presentations, and breakout groups
---

# Device Enablement for Large Meetings with Remote Attendees, Presentation, and Breakout Groups

## Purpose
Enables essential devices for large meetings with remote participants, presentations, and breakout groups.

## When to Use
- When `remote_attendees` is true
- When `breakout_groups` is true
- For meetings requiring presentation equipment
- For large group sessions

## Inputs / Expected Context
- Room booking request with `remote_attendees` or `breakout_groups` attributes
- No specific dependency on `large_meeting` or `training`

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room readiness | provides: basic lighting and occupancy tracking]
2. Enable video conferencing terminal (d) for remote attendees
3. Enable shared whiteboard link (f) for breakout groups
4. Confirm readiness with final check

## Verification
- On-list contains `d`, `f`, and devices from `main-lighting-and-door-sign`
- No conditional exceptions based on attributes

## Constraints / Guardrails
- Always requires `d` (remote_attendees) and `f` (breakout_groups)
- Depends on `main-lighting-and-door-sign` for universal room setup
- Must enable shared components before other devices
- No optional configurations for core requirements

## Output
Confirmed device setup for remote-enabled meetings with breakout capabilities
