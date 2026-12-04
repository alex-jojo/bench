---
name: multi-select-mr10-r08
description: |
  Provisional Skill for Instance R08 with breakout group delegation
---

# Provisional Skill for Instance R08

## Purpose
Provisional configuration for instance R08, including breakout group device activation delegation

## When to Use
- When booking attributes include `training: true` and `remote_attendees: true`
- When `breakout_groups: true` requires devices **a** and **b** to be on

## Inputs / Expected Context
- Observation of booking attributes
- Current device on-list state

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensures devices a and b are on]
2. If `training` is true and `remote_attendees` is true:
   - Confirm devices **a** and **b** are on (already handled by reuse reference if applicable)
3. Leave devices **d** and **e** on as they are already in correct state for large meetings
4. Turn off device **f** if it is on (not required when `breakout_groups` is false)

## Verification
- Confirm devices **a** and **b** are on if `breakout_groups` is true
- Confirm devices **d** and **e** remain on
- Confirm device **f** is off when not required

## Constraints / Guardrails
- Breakout group activation is handled by dedicated skill
- Device **f** is only turned off when `breakout_groups` is false
- This skill should not be used when `breakout_groups` is true without delegation

## Output
- Final on-list matching required configuration for current booking attributes
