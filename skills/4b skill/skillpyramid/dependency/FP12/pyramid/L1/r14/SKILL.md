---
name: dependency-fp12-r14
description: |
  Provisional Skill: The required output `door_positions` is missing from the inventory, [reuse skill: resolve-door-positions | when: door_positions missing | provides: locate scheduled openings in model coordinates].
---

# Provisional Skill: Door Position Resolution Dependency

## Purpose
Identify missing `door_positions` output and trigger resolution via canonical tool.

## When to Use
When `door_positions` is absent from confirmed inventory after all prior steps.

## Inputs / Expected Context
- Available outputs: `assembled_plan`, `metric_mosaic`, `room_boundaries`, `wall_network`
- Missing output: `door_positions`
- Required tool: `resolve_door_positions`

## Workflow
1. Check inventory for `door_positions`
2. [reuse skill: resolve-door-positions | when: door_positions missing | provides: locate scheduled openings in model coordinates]
3. Validate `door_positions` presence before publication

## Verification
Confirm `door_positions` exists in confirmed inventory prior to publishing.

## Constraints / Guardrails
- Only triggers when `door_positions` is explicitly missing
- Does not infer or derive `door_positions` from other outputs
- Depends on correct execution order of prior skills

## Output
Generated `door_positions` when missing, otherwise no output
