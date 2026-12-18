---
name: multi-select-mr10-r13
description: |
  Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations
---

# Provisional Skill: Device Requirements for Training Sessions with Remote Attendees and Presentations

## Purpose
Determines device requirements for training sessions involving remote attendees and presentations, building on foundational room setup.

## When to Use
- When organizing training sessions (`training = true`) with remote participants and presentations
- After completing the foundational room setup with main lighting and door occupancy sign

## Inputs / Expected Context
- `training` attribute set to true
- `remote_attendees` attribute set to true
- `presentation` attribute set to true
- Room preparation completed via `main-lighting-and-door-sign`

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: preparing room | provides: basic setup with lighting and occupancy sign]  
2. Enable lectern amplification (e) to support training sessions  
3. Enable video conferencing terminal (d) for remote attendees  
4. Enable projector (c) for presentations  
5. Confirm readiness with final check  

## Verification
- Main lighting (a) and door occupancy sign (b) are enabled via the shared skill  
- Lectern amplification (e), video conferencing terminal (d), and projector (c) are enabled based on their conditions  
- No conditional exceptions based on attributes  

## Constraints / Guardrails
- Always requires foundational setup via `main-lighting-and-door-sign`  
- Training-specific devices (e) must still be explicitly enabled  
- No optional configurations for core setup devices  
- Must enable shared skill before other devices

## Output
Confirmed device configuration for training sessions with remote attendees and presentations
