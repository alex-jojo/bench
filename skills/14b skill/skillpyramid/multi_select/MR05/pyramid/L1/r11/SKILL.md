---
name: multi-select-mr05-r11
description: |
  Provisional Skill for Training Session Setup with Shared Lighting/Sign Logic
---

# Provisional Skill for Training Session Setup with Shared Lighting/Sign Logic

## Purpose
Configure devices for training sessions with conditional lighting/occupancy infrastructure and core presentation requirements

## When to Use
Triggered for training sessions (training=true) with large_meeting=true, requiring core infrastructure and presentation equipment

## Inputs / Expected Context
- Observation of `training = true` and `large_meeting = true` in initial request
- Presentation attribute status (presentation=true)
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting/occupancy infrastructure]
2. Enable device `c` (Projector) when presentation=true
3. Enable device `e` (Lectern amplification) for training sessions with presentations

## Verification
- Devices `a` and `b` must be present in the final on-list via shared skill execution
- Devices `c` and `e` must be explicitly enabled when presentation=true
- Task success depends on correct inclusion of core infrastructure and presentation devices

## Constraints / Guardrails
- Only applies when `training = true` and `large_meeting = true`
- Requires explicit presentation check before enabling projector
- Excludes decorative/optional devices (`f`, `x`, `y`) by default

## Output
Devices `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `e` (Lectern amplification) enabled for large training sessions with presentations
