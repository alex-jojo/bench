---
name: multi-select-mr10-r15
description: |
  Enables essential devices for training sessions with remote attendees, reusing standard room setup components
---

# Training with Remote Attendees Setup

## Purpose
Configures room devices for training sessions with remote participants, leveraging standardized lighting and occupancy management.

## When to Use
- When `training = true` and `remote_attendees = true`
- For all meeting sizes (large or small)
- With or without breakout groups

## Inputs / Expected Context
- Room booking request with `training = true` and `remote_attendees = true`
- No specific attribute dependencies beyond training and remote attendance

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: room setup | provides: basic lighting and occupancy indication]
2. Enable lectern amplification (e) due to `training = true`
3. Activate video conferencing terminal (d) due to `remote_attendees = true`
4. Confirm readiness with final check

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled through reused skill
- Lectern amplification (e) and video conferencing terminal (d) are explicitly enabled
- No conditional exceptions based on attributes

## Constraints / Guardrails
- Always requires standard room setup via reused skill
- Lectern amplification (e) required for all training sessions
- Video conferencing terminal (d) required for remote attendees
- Must be enabled before final readiness confirmation

## Output
Confirmed training setup with standard lighting, occupancy indication, lectern amplification, and video conferencing capabilities
