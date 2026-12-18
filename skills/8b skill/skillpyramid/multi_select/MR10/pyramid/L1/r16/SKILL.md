---
name: multi-select-mr10-r16
description: |
  Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations
---

# Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations

## Purpose
Determines device requirements for training sessions involving remote attendees and presentations, relying on foundational room setup.

## When to Use
- When organizing training sessions with remote participants and presentations
- After confirming foundational room setup with main-lighting-and-door-sign

## Inputs / Expected Context
- Room booking attributes: training=true, remote_attendees=true, presentation=true
- Precondition: main-lighting-and-door-sign is already enabled

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: preparing room | provides: basic setup]
2. Enable Video conferencing terminal (d) for remote participants
3. Enable Lectern amplification (e) for presentations
4. Enable Projector (c) for visual content delivery
5. Confirm readiness with final check

## Verification
- Video conferencing terminal (d), Lectern amplification (e), and Projector (c) are enabled
- No extraneous devices (y, f) are included
- Foundation devices (a, b) are confirmed via reuse

## Constraints / Guardrails
- Requires main-lighting-and-door-sign to be active
- Cannot override foundational setup devices
- Only applies to training sessions with remote attendees and presentations
- Excludes decorative lights (y) and shared whiteboard (f) unless explicitly requested

## Output
Confirmed device configuration for training sessions with remote participation and presentations
