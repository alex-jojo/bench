---
name: multi-select-mr10-r09
description: |
  Provisional Skill: Device Requirements for Training Sessions with Large Groups and Breakout Groups
---

# Provisional Skill: Device Requirements for Training Sessions with Large Groups and Breakout Groups

## Purpose
Determines required devices for training sessions with large groups and breakout groups, building on foundational room setup.

## When to Use
- For training sessions (`training = true`) with large groups (`large_meeting = true`) and breakout groups (`breakout_groups = true`)
- When no remote attendees (`remote_attendees = false`) and no presentation (`presentation = false`)

## Inputs / Expected Context
- `training = true`
- `large_meeting = true`
- `breakout_groups = true`
- `remote_attendees = false`
- `presentation = false`

## Workflow
1. [reuse skill: main-lighting-and-door-sign | when: training = true | provides: basic room setup]
2. Enable video conferencing terminal (d) to support breakout group communication  
3. Confirm readiness with final check  

## Verification
- The reused skill's devices (a, b) are enabled in the on-list  
- Video conferencing terminal (d) is enabled  
- No conditional exceptions based on attributes  

## Constraints / Guardrails
- The reused skill's devices (a, b) are always required regardless of other attributes  
- Video conferencing terminal (d) is conditionally required for breakout groups  
- Must enable the reused skill before other devices  
- Cannot override the reused skill's mandatory device requirements
