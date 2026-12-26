---
name: dependency-fp05-r08
description: |
  Floor-Plan Model Assembly with Wall Network Reuse
---

# Floor-Plan Model Assembly with Wall Network Reuse

## Purpose
Assemble a complete floor-plan model by integrating wall networks, floor slabs, and openings, ensuring all structural dependencies are satisfied.

## When to Use
When finalizing a floor-plan model that requires connected walls, properly positioned openings, and validated room boundaries. Requires prior completion of wall-network-construction.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed for context)
- `floor_slabs` (from build_floor_slabs)
- `door_positions` (from resolve_door_positions)

## Workflow
1. [reuse skill: wall-network-construction | when: preparing wall geometry | provides: wall_network]
2. Generate full-height wall solids using `extrude_walls` → produces `wall_solids`
3. Cut scheduled openings in the wall solids using `cut_openings` → produces `walls_with_openings`
4. Confirm both `floor_slabs` and `walls_with_openings` are present in confirmed inventory before using `publish`

## Verification
- Confirm `walls_with_openings` is generated via `cut_openings`
- Ensure `floor_slabs` is present from `build_floor_slabs`
- Validate `complete_model` submission succeeds only when both artifacts are confirmed

## Constraints / Guardrails
- `wall_network` must be fully constructed before `extrude_walls` is executed
- `cut_openings` depends on valid `wall_solids` output
- `publish` fails if either `floor_slabs` or `walls_with_openings` is missing

## Output
`complete_model` - A validated floor-plan model containing connected walls with openings and integrated floor slabs.
