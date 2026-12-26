---
name: dependency-fp03-r08
description: |
  Wall Opening Preparation Workflow with Reused Floor Slab Generation
---

# Wall Opening Preparation Workflow

## Purpose
Provisional workflow to produce `walls_with_openings` by reusing a shared floor slab generation capability and executing required wall processing steps.

## When to Use
When needing to generate `walls_with_openings` for model completion, with `floor_slabs` already generated via a shared workflow.

## Inputs / Expected Context
- `door_positions` (from resolve_door_positions)
- `wall_solids` (from extrude_walls)
- `assembled_plan` (from stitch_sheets)

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: floor slab generation needed | provides: floor_slabs and room_boundaries]
2. Extrude walls to full height (extrude_walls)
3. Cut scheduled openings in wall solids (cut_openings)

## Verification
Confirm presence of `walls_with_openings` in inventory after execution

## Constraints / Guardrails
- Requires `wall_solids` as input (from extrude_walls)
- Cannot be used if `floor_slabs` are not already generated via the shared workflow
- Must execute `extrude_walls` → `cut_openings` sequence explicitly

## Output
- walls_with_openings (wall geometry with openings)
