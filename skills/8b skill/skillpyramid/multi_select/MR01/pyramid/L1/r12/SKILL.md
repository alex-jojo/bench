---
name: multi-select-mr01-r12
description: |
  Device Requirements for Large Meetings with Breakout Groups (reusing foundational lighting)
---

# Device Requirements for Large Meetings with Breakout Groups

## Purpose
Configures room devices for large meetings with breakout groups, reusing foundational lighting through a shared skill.

## When to Use
For large meetings (`large_meeting = true`) with breakout groups (`breakout_groups = true`) and no remote attendees (`remote_attendees = false`). Requires the mandatory `main-lighting` skill for visibility.

## Inputs / Expected Context
- `large_meeting = true`
- `breakout_groups = true`
- `remote_attendees = false`
- Implicit dependency on `main-lighting` skill for foundational lighting.

## Workflow
[reuse skill: main-lighting | when: lighting activation | provides: basic illumination]  
1. Enable `b` (Door occupancy sign) for large group management.  
2. Enable `y` (Decorative lights) to support breakout group ambiance.  
3. Enable `e` (Lectern amplification) for in-person audio needs.  
4. Evaluate conditional requirements like `f` (Shared whiteboard link) based on breakout group dynamics.  

## Verification
Confirm the on-list includes `b`, `y`, `e`, and the reused `main-lighting` skill. Validate task success through final device configuration.

## Constraints / Guardrails
- `main-lighting` is mandatory and cannot be omitted.  
- `f` (Shared whiteboard link) remains untested for breakout groups.  
- Decorative lights (`y`) may be context-dependent but are included for ambiance.  

## Output
Configured room setup with foundational lighting, door signage, ambient lighting, and audio support for large breakout meetings.
