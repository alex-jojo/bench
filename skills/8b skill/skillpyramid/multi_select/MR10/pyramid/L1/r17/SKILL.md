---
name: device-requirements-training-remote-large
description: |
  Skill for device setup in training sessions with remote attendees and large groups, reusing shared lighting and occupancy management
---

# Device Requirements for Training with Remote Attendees and Large Groups

## Purpose
Configures essential devices for training sessions with remote participants and large groups, leveraging shared room setup capabilities.

## When to Use
- When organizing training sessions (`training` is true)
- With remote attendees (`remote_attendees` is true)
- For large group meetings (`large_meeting` is true)

## Inputs / Expected Context
- Room booking request
- `training` attribute set to true
- `remote_attendees` attribute set to true
- `large_meeting` attribute set to true

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: any room setup | provides: basic lighting and occupancy sign]
2. Enable video conferencing terminal (d) to support remote attendees
3. Activate lectern amplification (e) for training sessions
4. Confirm readiness with final check

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled via shared skill
- Video conferencing terminal (d) and lectern amplification (e) are enabled
- No conditional exceptions based on attributes

## Constraints / Guardrails
- Always requires main lighting and door occupancy sign
- Must enable video conferencing terminal for remote attendees
- Must activate lectern amplification for training sessions
- Cannot omit shared room setup components

## Output
Confirmed device configuration for training with remote attendees and large groups
