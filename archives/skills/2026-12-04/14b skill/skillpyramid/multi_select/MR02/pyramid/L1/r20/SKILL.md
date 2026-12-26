---
name: multi-select-mr02-r20
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Handle room setup when multiple booking attributes (presentation, remote_attendees, training, breakout_groups) are true, leveraging the breakout-group-device-control atomic skill for core breakout group requirements.

## When to Use
When booking attributes include `presentation: true`, `remote_attendees: true`, `training: true`, and `breakout_groups: true` simultaneously.

## Inputs / Expected Context
- Observation of all four attributes: `presentation: true`, `remote_attendees: true`, `training: true`, `breakout_groups: true`.
- Current device states from the initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: core breakout group device setup]
2. After ensuring devices **a** and **b** are on (via breakout-group-device-control), verify additional attributes:
   - If `presentation: true`, ensure devices **c**, **d**, **f** are on.
   - If `remote_attendees: true`, ensure devices **c**, **d**, **f** are on.
   - If `training: true`, ensure devices **c**, **d**, **f** are on.
3. Ensure devices **x** and **y** are off.
4. Confirm final on-list includes **a**, **b**, **c**, **d**, **f** and excludes **x**, **y** using `ready()`.

## Verification
- Final on-list must be `["a", "b", "c", "d", "f"]`.
- Devices **x** and **y** must be off.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when all four attributes** (`presentation`, `remote_attendees`, `training`, `breakout_groups`) are true.
- Conflicts with other attributes are resolved by higher-level skills extending the breakout-group-device-control base.
- This skill assumes **additional device requirements** (c, d, f) are handled by other attributes beyond the breakout-group core rule.

## Output
- Devices **a**, **b**, **c**, **d**, **f** are on.
- Devices **x**, **y** are off.
- The room is marked as ready (`ready()` call succeeds).
