---
name: multi-select-mr05-r04
description: |
  Provisional Skill for Instance R04 with shared lighting/occupancy delegation
---

# Provisional Skill for Instance R04

## Purpose
Enable projector (c) for meetings with presentations while delegating core lighting/occupancy setup to shared skill when large_meeting=true

## When to Use
Triggered by conditions in R04:  
- `large_meeting = true` (requires shared lighting/occupancy setup)  
- `presentation = true` (requires projector activation)

## Inputs / Expected Context
- Observation of `large_meeting = true` in initial request  
- Observation of `presentation = true` in initial request  
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy setup]  
2. Enable device `c` (Projector) when `presentation = true`

## Verification
- Devices `a` and `b` must be present in the final on-list when `large_meeting = true`  
- Device `c` must be enabled when `presentation = true`  
- Task success confirmed when all required devices are enabled

## Constraints / Guardrails
- Only applies to R04-specific conditions  
- Does not consider breakout groups, remote attendees, or training requirements  
- Shared skill delegation only occurs when `large_meeting = true`

## Output
Devices `a` (Main lighting), `b` (Door occupancy sign), and `c` (Projector) enabled based on meeting type and presentation requirements
