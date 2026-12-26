---
name: dependency-fp05-r20
description: |
  Wall Model Construction with Openings (delegates to wall-network-construction)
---

# Wall Model Construction with Openings

## Purpose
Generate `walls_with_openings` by extruding walls and cutting openings, relying on a validated wall network generated via `wall-network-construction`.

## When to Use
When constructing wall geometry with scheduled openings, ensuring `wall_network` is available (either pre-existing or generated via `wall-network-construction`).

## Inputs / Expected Context
- `door_positions` (from resolve_door_positions or similar)
- `wall_network` (from wall-network-construction or stitch_sheets, if not in starting_stock)
- `wall_footprints` (from build_wall_footprints, if `wall_network` is not used)

## Workflow
1. [reuse skill: wall-network-construction | when: wall_network missing | provides: coherent wall network]
2. Build wall footprints using `build_wall_footprints` → produces `wall_footprints`
3. Extrude walls using `extrude_walls` (requires `wall_footprints`) → produces `wall_solids`
4. Cut openings using `cut_openings` (requires `wall_solids` and `door_positions`) → produces `walls_with_openings`

## Verification
Confirm `walls_with_openings` is present in available_outputs and validated as a complete wall model with openings.

## Constraints / Guardrails
- If `wall_network` is missing, explicitly invoke `wall-network-construction` before proceeding.
- `wall_network` must be validated as a continuous structural framework before downstream operations.
- Cannot reuse incomplete or unvalidated `wall_footprints` or `door_positions`.

## Output
`walls_with_openings` - A complete wall model with openings positioned according to `door_positions`.
