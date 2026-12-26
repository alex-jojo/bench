---
name: dependency-fp05-r09
description: |
  Provisional Skill: Assemble Floor-Plan Model with Door Openings
---

# Dependency-FP05-R09

## Purpose
Assemble a complete floor-plan model with door openings by coordinating wall extrusion, door positioning, and room tracing.

## When to Use
When finalizing a floor-plan model that includes door openings and room boundaries for publication. Requires prior wall-axis extraction and assembled plan context.

## Inputs / Expected Context
- `wall_axes` (from `extract_wall_axes`)
- `assembled_plan` (from `stitch_sheets`, if needed for context)
- [reuse skill: wall-network-construction | when: wall geometry preparation | provides: connected wall network]

## Workflow
1. Ensure wall axes are extracted and assembled into a plan.
2. [reuse skill: wall-network-construction | when: wall geometry preparation | provides: connected wall network]
3. Extrude walls into solids (`extrude_walls`) using the connected wall network.
4. Resolve door positions in model coordinates (`resolve_door_positions`).
5. Cut openings in wall solids (`cut_openings`) to produce `walls_with_openings`.
6. Trace enclosed rooms (`trace_rooms`) and build floor slabs (`build_floor_slabs`).
7. Confirm all required outputs are present before publishing.

## Verification
- Confirm `walls_with_openings`, `floor_slabs`, and `room_boundaries` are in available_outputs.
- Validate `wall_network` was produced by `wall-network-construction` and consumed by downstream operations.

## Constraints / Guardrails
- Must follow `extrude_walls` → `resolve_door_positions` → `cut_openings` order.
- `wall_network` must be validated before extruding walls.
- Cannot reuse incomplete or unvalidated `wall_axes` inputs.
- Output is irreversibly consumed by downstream operations like `trace_rooms` or `publish`.

## Output
`complete_model` - A finalized floor-plan model with door openings, room boundaries, and floor slabs ready for publication.
