---
name: dependency-fp05-r14
description: |
  Provisional Skill: Wall Opening Fabrication Workflow
---

# Wall Opening Fabrication Workflow

## Purpose
Produce `walls_with_openings` by fabricating wall geometry with openings using a connected wall network as foundational input.

## When to Use
When starting with `assembled_plan`, `wall_axes`, and calibration metrics (`east_metric`, `west_metric`), and requiring wall openings for final output.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from `calibrate_east_sheet` and `calibrate_west_sheet`)
- Available tools: `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`

## Workflow
1. [reuse skill: wall-network-preparation | when: assembled_plan available | provides: wall_network]  
2. **Build wall footprints** (`build_wall_footprints`) to define base geometry.  
3. **Extrude walls** (`extrude_walls`) to create full-height solids.  
4. **Resolve door positions** (`resolve_door_positions`) to map openings to model coordinates.  
5. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions`.  

## Verification
Confirm `walls_with_openings` is present in available_outputs after execution.

## Constraints / Guardrails
- Requires valid `assembled_plan` with aligned fragments
- Cannot reuse incomplete outputs (e.g., `wall_axes` without `split_axes`)
- Must execute `weld_endpoints` to ensure connected wall segments

## Output
`walls_with_openings` (wall geometry with scheduled openings ready for final output)
