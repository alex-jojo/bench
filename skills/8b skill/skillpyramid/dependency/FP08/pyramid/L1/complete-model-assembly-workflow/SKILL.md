---
name: complete-model-assembly-workflow
description: |
  High-level sequential workflow for assembling complete architectural models from fragmented data
---

### Complete Model Assembly Workflow

## Purpose
Orchestrate the integration of spatial data, structural elements, and functional components to produce a complete architectural model.

## When to Use
When assembling a complete model from fragmented plan data, requiring sequential processing of walls, floors, openings, and spatial relationships.

## Inputs / Expected Context
- Fragmented plan data (e.g., `assembled_plan`, `metric_mosaic`)
- Precomputed wall networks (`wall_network`, `split_axes`)
- Available tools: `extrude_walls`, `trace_rooms`, `build_floor_slabs`, `resolve_door_positions`, `cut_openings`, `publish`

## Workflow
1. **Structural Foundation**: Extrude wall footprints into full-height solids (`extrude_walls`) using precomputed wall networks.
2. **Spatial Definition**: Trace room boundaries from wall solids to establish spatial context (`trace_rooms`).
3. **Floor Integration**: Construct floor slabs based on room boundaries and wall footprints (`build_floor_slabs`).
4. **Functional Integration**: Resolve door positions using wall solids and spatial data (`resolve_door_positions`).
5. **Opening Implementation**: Cut openings in wall solids using resolved door positions (`cut_openings`).
6. **Final Publication**: Publish the complete model once all components (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are validated.

## Verification
Confirm all intermediate outputs are present in inventory before advancing to next step. Final `publish` succeeds only when all deliverables are complete.

## Constraints / Guardrails
- Strict sequential dependency: Each step requires prior outputs (e.g., `wall_solids` for `trace_rooms`).
- No parallel processing: Steps must follow the defined order to maintain spatial consistency.
- Publication failure if any prerequisite is missing (e.g., missing `floor_slabs` or `walls_with_openings`).

## Output
A complete architectural model with integrated walls, floors, room boundaries, and door openings ready for final delivery.
