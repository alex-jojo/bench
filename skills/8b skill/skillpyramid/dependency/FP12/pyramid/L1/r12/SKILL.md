---
name: dependency-fp12-r12
description: |
  Provisional Skill: Sequence of Operations for Complete Model Assembly
---

# Provisional Skill: Sequence of Operations for Complete Model Assembly

## Purpose
Assemble a complete architectural model by sequentially executing core operations with verified dependencies.

## When to Use
When constructing a full model from raw plan data, requiring room tracing, wall extrusion, and door positioning before final publication.

## Inputs / Expected Context
- `assembled_plan` from `stitch_sheets` or `metric_mosaic` from `calibrate_mosaic`
- `split_axes` and `wall_network` from prior intersection handling
- Validated wall geometry ensuring no missing intersections or endpoints

## Workflow
1. **Trace rooms** (`trace_rooms`) to establish `room_boundaries`.  
2. **Build floor slabs** (`build_floor_slabs`) and **wall footprints** (`build_wall_footprints`).  
3. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
4. [reuse skill: resolve-door-positions | when: extrude_walls | provides: door_positions]  
5. **Cut openings** (`cut_openings`) to produce `walls_with_openings`.  
6. **Publish** (`publish`) the final model.  

## Verification
Confirm `walls_with_openings` appears in `available_outputs` after execution. Validate that `door_positions` is correctly referenced as an intermediate output.

## Constraints / Guardrails
- Requires `assembled_plan` or `metric_mosaic` for calibration context
- Cannot proceed without validated `wall_network` or `wall_solids`
- `resolve-door-positions` must execute before `cut_openings` to ensure accurate openings
- Skipping `split_intersections` or `weld_endpoints` is permitted if `wall_network` is already available

## Output
`walls_with_openings` - Complete wall structure with precisely located door openings
