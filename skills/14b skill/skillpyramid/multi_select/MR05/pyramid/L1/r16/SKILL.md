---
name: multi-select-mr05-r16
description: |
  Provisional Skill for Instance R16 with shared lighting/occupancy delegation
---

# Provisional Skill for Instance R16

## Purpose
Configure devices for a large meeting with remote attendees, presentation, and breakout groups (no training)

## When to Use
Triggered when:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `presentation = true`  
- `breakout_groups = true`  
- `training = false`

## Inputs / Expected Context
- Initial request with the above attributes
- Device catalog with IDs a-f, x-y
- Policy that device names do not imply requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy setup]
2. Enable device `c` (Projector)
3. Enable device `d` (Video conferencing terminal)
4. Enable device `f` (Shared whiteboard link)

## Verification
- Final on-list must contain: `a`, `b`, `c`, `d`, `f`  
- `e` (Lectern amplification) must be excluded  
- Task success confirmed only when all required devices are enabled and no extraneous devices are present

## Constraints / Guardrails
- Only applicable for the specific attribute combination  
- Cannot be used for meetings without breakout groups or with training  
- `e` must never be enabled in this configuration  
- Background music (x) and decorative lights (y) are not tested for this scenario

## Output
Confirmed room readiness with devices:  
- `a` (Main lighting)  
- `b` (Door occupancy sign)  
- `c` (Projector)  
- `d` (Video conferencing terminal)  
- `f` (Shared whiteboard link)
