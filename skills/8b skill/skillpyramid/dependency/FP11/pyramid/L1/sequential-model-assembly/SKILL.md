---
name: sequential-model-assembly
description: |
  High-level workflow for constructing complete architectural models through sequential dependency resolution
---

# Sequential Model Assembly

## Purpose
Orchestrate the stepwise construction of complete architectural models by resolving dependencies between structural elements, room boundaries, and door placements.

## When to Use
When assembling models requiring floor slabs, wall solids, door openings, and final publication. Applies to workflows with calibrated fragments, wall networks, and room boundaries as prerequisites.

## Inputs / Expected Context
- Calibrated plan fragments (`east_metric`, `west_metric`)
- Wall network (`wall_network`) from axis processing
- Room boundaries (`room_boundaries`) from room tracing
- Starting inventory with `assembled_plan` and `split_axes`

## Workflow
1. **Foundation Setup**: 
   - Calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`)
   - Stitch sheets (`stitch_sheets`) for plan alignment
2. **Wall Structure**:
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`)
   - Trace rooms (`trace_rooms`) to define `room_boundaries`
3. **Floor Construction**:
   - Build floor slabs (`build_floor_slabs`) using `room_boundaries`
4. **Wall Development**:
   - Extrude walls (`extrude_walls`) to create `wall_solids`
   - Resolve door positions (`resolve_door_positions`) using `wall_network`
5. **Final Assembly**:
   - Cut openings (`cut_openings`) with door coordinates
   - Publish (`publish`) only after all structural elements (`floor_slabs`, `walls_with_openings`) are confirmed

## Verification
Confirm `available_outputs` includes: 
- `floor_slabs` 
- `walls_with_openings` 
- `door_positions` 
- `assembled_plan`

## Constraints / Guardrails
- Strict sequential execution: missing predecessors void the workflow
- Cannot omit critical dependencies (e.g., `extrude_walls` before `cut_openings`)
- Publication requires all structural components to be explicitly generated

## Output
Complete architectural model with floors, walls, door openings, and calibrated plan alignment
