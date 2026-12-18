---
name: device-requirements-training-breakout
description: |
  Provides device requirements for training sessions with breakout groups
---

# Device Requirements for Training Sessions with Breakout Groups

## Purpose
Enables essential devices for training sessions with breakout groups, building on foundational room setup.

## When to Use
- For training sessions with breakout groups (breakout_groups: true)
- When no presentation is planned (presentation: false)
- When all attendees are in-person (remote_attendees: false)

## Inputs / Expected Context
- Training session confirmed (training: true)
- Breakout groups required (breakout_groups: true)
- No remote attendees (remote_attendees: false)
- No presentation planned (presentation: false)

## Workflow
1. [reuse skill: main-lighting-and-door-sign | provides: basic lighting and occupancy indication]
2. Enable Lectern amplification (e) for training sessions
3. Confirm readiness with final check

## Verification
- Main lighting (a) and Door occupancy sign (b) are enabled via shared setup
- Lectern amplification (e) is enabled for training
- No unnecessary devices (d, x, y) are included
- Breakout group requirements are met without additional devices

## Constraints / Guardrails
- Requires foundational setup from main-lighting-and-door-sign
- Lectern amplification (e) is mandatory for training
- Video conferencing (d) is excluded for in-person-only sessions
- No decorative lights (y) or background music (x) required
- Must be used in conjunction with breakout group workflows

## Output
Confirmed device configuration for training sessions with breakout groups: a, b, e
