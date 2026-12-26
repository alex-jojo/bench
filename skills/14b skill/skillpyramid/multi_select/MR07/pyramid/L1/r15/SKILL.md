---
name: multi-select-mr07-r15
description: |
  Provisional Skill for Training Sessions with Breakout Groups
---

# Provisional Skill for Training Sessions with Breakout Groups

## Purpose
Provide device configuration for training sessions with breakout groups, delegating foundational lighting setup to a shared capability.

## When to Use
When:  
- `training` = true  
- `presentation` = true  
- `breakout_groups` = true  
- `remote_attendees` = false  
- `large_meeting` = false  

## Inputs / Expected Context
- The room is configured for a training session with breakout groups  
- `remote_attendees` = false (no remote participants)  
- `large_meeting` = false (small group size)  
- Devices `b`, `c`, `e`, and `f` are available in the catalog  

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]  
2. Enable device "b" (Door occupancy sign) using enable_device("b")  
3. Enable device "c" (Projector) using enable_device("c")  
4. Enable device "e" (Lectern amplification) using enable_device("e")  
5. Enable device "f" (Shared whiteboard link) using enable_device("f")  
6. Confirm the on-list contains exactly `a`, `b`, `c`, `e`, `f` before calling ready()  

## Verification
- The on-list must contain `a`, `b`, `c`, `e`, `f`  
- No extra devices (`d`, `y`) should be present  
- Task success is confirmed only when the final on-list matches required devices  

## Constraints / Guardrails
- Main lighting activation is managed by the shared skill `enable-main-lighting-on-room-ready`  
- Cannot enable `d` (Video conferencing terminal) or `y` (Decorative lights) for this configuration  
- Task fails if extra devices are enabled or required devices are missing  

## Output
- Room readiness confirmed with required devices enabled: `a`, `b`, `c`, `e`, `f`  
- Task success only when no extra devices are present in the final on-list
