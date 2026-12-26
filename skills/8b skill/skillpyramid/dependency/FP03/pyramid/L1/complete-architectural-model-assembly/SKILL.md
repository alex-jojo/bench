---
name: complete-architectural-model-assembly
description: |
  High-level schema for assembling complete architectural models through sequential wall network creation, room boundary tracing, floor slab construction, door position resolution, and wall openings integration.
---

### Complete Architectural Model Assembly

## Purpose
A structured workflow that composes lower-level skills to build comprehensive architectural models, ensuring all critical components (walls, rooms, floors, openings) are systematically integrated.

## When to Use
When assembling models from fragmented plans requiring wall networks, room boundaries, floor slabs, and door openings, with starting_stock including calibrated fragments, wall axes, and assembled plans.

## Inputs / Expected Context
- Calibrated fragments (`east_metric`, `west_metric`)
- Assembled plan (`assembled_plan`)
- Wall axes (`wall_axes`)
- Predefined room boundaries or wall networks
- Door schedules or opening specifications

## Workflow
1. **Fragment Calibration**: Calibrate east/west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch into a common frame (`stitch_sheets`) to form `assembled_plan`.
2. **Wall Network Creation**: 
   - Extract wall axes (`extract_wall_axes`)
   - Split intersections (`split_intersections`)
   - Weld endpoints into a unified network (`weld_endpoints`)
3. **Room Boundary Tracing**: Use the wall network to identify enclosed rooms and their boundaries (`trace_rooms`).
4. **Floor Slab Construction**: Build floor slabs based on room boundaries (`build_floor_slabs`).
5. **Door Position Resolution**: Resolve door positions using wall geometry and room boundaries (`resolve_door_positions`).
6. **Wall Openings Integration**: 
   - Extrude walls into solids (`extrude_walls`)
   - Cut openings at resolved door positions (`cut_openings`)
7. **Final Publication**: Validate all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) and publish the complete model.

## Verification
- Confirm all intermediate outputs (`wall_network`, `room_boundaries`, `floor_slabs`, `walls_with_openings`) are in `available_outputs` before submission.
- Ensure publication succeeds only after all dependencies are fulfilled.

## Constraints / Guardrails
- Steps must follow strict sequence: wall network → room tracing → floor slabs → door resolution → openings.
- Missing any intermediate output (e.g., `wall_network`) voids the candidate.
- Cannot omit critical tools like `cut_openings` or `build_floor_slabs` without failing publication.

## Output
A complete architectural model with walls, rooms, floor slabs, and scheduled door openings, ready for final delivery.
