---
name: dependency-fp05-r17
description: |
  Provisional Skill: Wall Opening Preparation Workflow with Reused Wall Network Construction
---

# Wall Opening Preparation Workflow with Reused Wall Network Construction

## Purpose
Generate walls with openings by extruding walls, resolving door positions, and cutting openings, using a preconstructed wall network.

## When to Use
When preparing wall geometry for door positioning, extrusion, or room boundary tracing. Required before operations dependent on a unified wall structure with openings.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed for context)
- `wall_network` (from wall-network-construction)

## Workflow
1. [reuse skill: wall-network-construction | when: wall axes are extracted | provides: connected wall network]
2. Extrude wall footprints into full-height solids using `extrude_walls` → produces `wall_solids`
3. Locate scheduled openings in model coordinates using `resolve_door_positions` → produces `door_positions`
4. Cut openings in wall solids using `cut_openings` → produces `walls_with_openings`

## Verification
Confirm `walls_with_openings` is present in available_outputs and validated as a structural framework with openings.

## Constraints / Guardrails
- Must follow `wall_network` → `extrude_walls` → `resolve_door_positions` → `cut_openings` order; reversing may produce invalid geometry.
- Cannot reuse incomplete or unvalidated `wall_axes` or `wall_network` inputs.
- Output is irreversibly consumed by downstream operations like `publish` or `trace_rooms`.

## Output
`walls_with_openings` - A full-height wall structure with scheduled openings defined in model coordinates.
