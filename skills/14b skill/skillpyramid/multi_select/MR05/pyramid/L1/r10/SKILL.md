---
name: multi-select-mr05-r10
description: |
  Provisional Skill for Instance R10 with shared lighting/occupancy logic
---

# Provisional Skill for Instance R10

## Purpose
Handle device requirements for small in-person meetings without presentations, with optional breakout groups

## When to Use
Triggered for small in-person meetings with no presentation, regardless of breakout groups

## Inputs / Expected Context
- Observation of `small group`, `in-person`, `no presentation`
- Optional presence of `breakout groups`
- No explicit override for lighting/occupancy requirements

## Workflow
1. [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: `large_meeting = true` | provides: core lighting/occupancy setup]
2. Enable device `a` (Main lighting) for small in-person meetings without presentations
3. Enable device `b` (Door occupancy sign) for small in-person meetings
4. Confirm devices are on the list before proceeding to other attribute-specific device selections

## Verification
- Devices `a` and `b` must be present in the final on-list when `large_meeting = true` (via shared logic)
- For small meetings, `a` and `b` must be enabled even without `large_meeting = true`
- No reward is given for enabling these devices if `large_meeting = false`

## Constraints / Guardrails
- Only applies when `small group` and `in-person` with `no presentation`
- Does not consider `large_meeting` for small group scenarios
- Cannot be used as a standalone solution for meetings with other specific requirements

## Output
Devices `a` (Main lighting) and `b` (Door occupancy sign) enabled and included in the final on-list, with shared logic for large meetings
