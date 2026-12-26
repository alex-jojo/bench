---
name: dependency-fp05-r19
description: |
  Provisional Skill: Floor-Plan Model Completion Workflow
---

# Floor-Plan Model Completion Workflow

## Purpose
Generate a complete floor-plan model (`complete_model`) by ensuring all structural components and openings are present in the confirmed inventory.

## When to Use
When the target is `complete_model` and starting_stock includes partial components like `source_sheets` or `west_metric`. Requires explicit generation of `floor_slabs` and `walls_with_openings` before submission.

## Inputs / Expected Context
- `source_sheets` (east/west fragments)
- `west_metric` (from calibrate_west_sheet)
- `floor_slabs` (from build_floor_slabs)
- `walls_with_openings` (from cut_openings, requiring `wall_solids` and `door_positions`)

## Workflow
1. Calibrate east fragment using `calibrate_east_sheet` → produces `east_metric`
2. Stitch fragments into a common frame using `stitch_sheets` → produces `assembled_plan`
3. Extract wall axes across the plan using `extract_wall_axes` → produces `wall_axes`
4. [reuse skill: wall-network-construction | when: preparing structural framework | provides: wall_network]
5. Build floor slabs using `build_floor_slabs` → produces `floor_slabs`
6. Generate wall solids using `extrude_walls` (requires `wall_network`)
7. Resolve door positions using `resolve_door_positions` → produces `door_positions`
8. Cut openings in wall solids using `cut_openings` → produces `walls_with_openings`

## Verification
Confirm both `floor_slabs` and `walls_with_openings` are present in available_outputs before submission. Validate `wall_network` is topologically connected.

## Constraints / Guardrails
- Must generate `floor_slabs` and `walls_with_openings` explicitly; structural framework alone is insufficient.
- `wall_network` must be validated before downstream operations.
- Cannot proceed to publication without both required components.

## Output
`complete_model` - A floor-plan model containing validated `floor_slabs` and `walls_with_openings` ready for submission.
