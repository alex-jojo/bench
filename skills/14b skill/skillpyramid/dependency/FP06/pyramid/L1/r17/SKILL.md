---
name: dependency-fp06-r17
description: |
  Provisional Skill: Floor Slab Dependency for Model Completion
---

# Floor Slab Dependency for Model Completion

## Purpose
Ensure floor slabs are generated and validated as a prerequisite for model completion, while reusing foundational wall network construction.

## When to Use
When preparing for final model publication, especially when room floors are explicitly required in the work order.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- `wall_network` (via reuse of wall-axis-network-construction)

## Workflow
1. [reuse skill: wall-axis-network-construction | when: wall geometry preparation | provides: connected wall network]
2. Build wall footprints using `build_wall_footprints`
3. Extrude walls to full height using `extrude_walls`
4. Resolve door positions in model coordinates using `resolve_door_positions`
5. Cut scheduled openings in wall solids using `cut_openings`

## Verification
Confirm both `floor_slabs` and `walls_with_openings` are present in inventory before final publication

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- `floor_slabs` must be explicitly generated for room floor deliverables

## Output
`walls_with_openings` (wall solids with openings) and `floor_slabs` (room floor geometry)
