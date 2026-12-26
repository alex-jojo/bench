---
name: multi-select-mr05-r19
description: |
  Provisional Skill for Training Sessions with Shared Lighting Logic
---

# Provisional Skill for Training Sessions with Shared Lighting Logic

## Purpose
Automatically enable training-specific devices while reusing core lighting logic for large meetings

## When to Use
Triggered when `training` is true, with optional reuse of lighting devices when `large_meeting = true`

## Inputs / Expected Context
- Observation of `training = true` in the initial request
- Optional observation of `large_meeting = true` for lighting reuse
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: enables a and b]
2. Enable device `e` (Lectern amplification)
3. Confirm devices are on the list before proceeding to other attribute-specific device selections

## Verification
- Devices `e` must be present in the final on-list
- Devices `a` and `b` are conditionally present only when `large_meeting = true`
- No reward is given for enabling these devices if `training = false`

## Constraints / Guardrails
- Only applies when `training = true`
- Lighting devices (a and b) are reused only when `large_meeting = true`
- Cannot be used as a standalone solution for meetings with other specific requirements

## Output
Devices `e` (Lectern amplification) enabled and included in the final on-list, with optional `a` and `b` based on `large_meeting` status
