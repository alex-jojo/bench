---
name: wall-component-assembly-sequence
description: |
  High-level procedural pattern for generating walls with scheduled openings
---

# Wall-Component-Assembly-Sequence

## Purpose
Define the structural workflow for generating walls with openings as a reusable composition pattern across different starting conditions.

## When to Use
When the deliverable requires `walls_with_openings` as a component of a larger model (e.g., `complete_model`), and wall foundations, door positions, and calibration data are available in starting_stock.

## Inputs / Expected Context
- `assembled_plan` or fragment calibrations (`calibrate_east_sheet`, `calibrate_west_sheet`)
- `wall_footprints` or `wall_network` for foundational geometry
- `door_positions` for scheduled openings
- `metric_mosaic` or `split_axes` for coordinate alignment

## Workflow
1. **Construct Wall Foundations**: Use `build_wall_footprints` or derive wall geometry from `wall_network` to establish base wall elements.
2. **Generate Wall Solids**: Execute `extrude_walls` to convert 2D wall data into full-height 3D solids.
3. **Position Openings**: Run `resolve_door_positions` to determine precise locations for door openings in model coordinates.
4. **Finalize Wall Geometry**: Apply `cut_openings` to subtract openings from wall solids, producing `walls_with_openings`.

## Verification
Confirm presence of `walls_with_openings` in the confirmed inventory before proceeding to model publication. Ensure all intermediate outputs (`wall_solids`, `door_positions`) are validated.

## Constraints / Guardrails
- `extrude_walls` must precede `cut_openings` to ensure wall solids are available for modification.
- `resolve_door_positions` must be executed after wall geometry is finalized (via `extrude_walls` or `weld_endpoints`).
- Starting_stock must include either `wall_footprints` or `wall_network` to avoid voiding the candidate through redundant operations.

## Output
A complete set of wall components with scheduled openings (`walls_with_openings`) ready for integration into larger model assemblies.
