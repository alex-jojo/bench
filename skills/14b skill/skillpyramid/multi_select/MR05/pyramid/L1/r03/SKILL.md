---
name: multi-select-mr05-r03
description: |
  Provisional Skill for Device Setup with Reused Lighting/Occupancy Logic
---

# Provisional Skill for Device Setup with Reused Lighting/Occupancy Logic

## Purpose
Provisional device setup logic for meetings requiring presentation or training devices, delegating lighting/occupancy requirements to a shared skill when `large_meeting = true`.

## When to Use
Triggered for meetings with `presentation = true` or `training = true`, optionally with `large_meeting = true`.

## Inputs / Expected Context
- Observation of `presentation = true` or `training = true`
- Optional observation of `large_meeting = true`
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: core lighting/occupancy setup]
2. If `presentation = true`, enable device `c` (Projector)
3. If `training = true`, enable device `e` (Lectern amplification)
4. Confirm all required devices are on the list before submission

## Verification
- When `large_meeting = true`, devices `a` and `b` must be present (via reuse reference)
- When `presentation = true`, device `c` must be enabled
- When `training = true`, device `e` must be enabled
- No reward is given for enabling devices `a` or `b` if `large_meeting = false`

## Constraints / Guardrails
- Only applies when `presentation = true` or `training = true`
- Delegates lighting/occupancy logic to shared skill when `large_meeting = true`
- Cannot be used as a standalone solution for meetings with other specific requirements

## Output
Devices `c` (Projector) and/or `e` (Lectern amplification) enabled, with `a` and `b` enabled via reuse reference if `large_meeting = true`
