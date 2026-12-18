---
name: device-requirements-breakout-groups
description: |
  Determines device requirements for breakout groups with foundational room setup
---

# Device Requirements for Breakout Groups  
## Purpose  
Configures room devices for breakout group sessions using foundational setup and whiteboard link.  

## When to Use  
- When `breakout_groups` is true  
- After foundational room setup with main lighting and door occupancy sign  

## Inputs / Expected Context  
- `breakout_groups` attribute value  
- Confirmed foundational setup via [reuse skill: main-lighting-and-door-sign]  

## Workflow  
1. [reuse skill: main-lighting-and-door-sign | when: room readiness | provides: basic lighting and occupancy indication]  
2. If `breakout_groups` is true, enable Shared whiteboard link (f)  
3. Confirm readiness with final check  

## Verification  
- Foundational devices (a, b) confirmed via shared skill  
- Shared whiteboard link (f) enabled when breakout_groups = true  
- No unnecessary devices in final on-list  

## Constraints / Guardrails  
- Requires successful foundational setup before activation  
- Excludes video conferencing terminal (d) when `remote_attendees` = false  
- Cannot enable optional devices like projector (c) or background music (x)  

## Output  
Confirmed breakout group configuration with shared whiteboard link and foundational setup
