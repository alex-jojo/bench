---
name: dependency-fp05-r10
description: |
  Provisional Skill: Wall Model Assembly Workflow with Reused Wall Network Construction
---

# Wall Model Assembly Workflow with Reused Wall Network Construction

## Purpose
Generate `walls_with_openings` by reusing `wall_network` from `wall_axes` and executing extrusion, door positioning, and cutting steps.

## When to Use
When `wall_axes` are available and `wall_footprints` are not in starting_stock. Required for work orders needing `walls_with_openings` with explicit door openings.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed for context)

## Workflow
1. [reuse skill: wall-network-construction | when: wall_axes available | provides: wall_network] to generate a connected wall network from `wall_axes`.
2. **Extrude walls** (`extrude_walls`) to generate `wall_solids` from `wall_footprints` (requires prior generation via `build_wall_footprints` if not in starting_stock).
3. **Resolve door positions** (`resolve_door_positions`) to produce `door_positions`.
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to yield `walls_with_openings`.

## Verification
Confirm `walls_with_openings` is present in available_outputs and validated as a complete wall model with door openings. Ensure `wall_network`, `wall_solids`, and `door_positions` are present in intermediate inventory.

## Constraints / Guardrails
- Must follow `split_intersections` → `weld_endpoints` order in `wall-network-construction`; reversing may produce invalid geometry.
- `extrude_walls` requires `wall_footprints` (not in starting_stock), which must be generated via `build_wall_footprints` if unprovided.
- `cut_openings` depends on both `wall_solids` and `door_positions`; skipping either will fail.
- Output is irreversibly consumed by downstream operations.

## Output
`walls_with_openings` - A complete wall model with door openings, ready for further processing or export.
