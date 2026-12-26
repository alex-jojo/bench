---
name: floor-plan-model-assembly
description: |
  Abstract workflow for assembling complete floor-plan models through sequential processing of walls, rooms, and openings
---

# Floor-Plan Model Assembly Workflow

## Purpose
Orchestrate the sequential processing required to assemble a complete floor-plan model from fragmented drawings, including wall formation, door positioning, and floor slab construction.

## When to Use
When assembling a complete architectural model from calibrated drawing fragments (east/west metric sheets), requiring wall networks, room boundaries, and door openings.

## Inputs / Expected Context
- Calibrated drawing fragments (`east_metric`, `west_metric`)
- Assembled plan (`assembled_plan`)
- Wall network (`wall_network`) or its prerequisites
- Door positions (`door_positions`) or scheduling data
- Room boundaries (`room_boundaries`) or tracing capabilities

## Workflow
1. **Wall Network Formation**:  
   - Stitch sheets (`stitch_sheets`)  
   - Extract wall axes (`extract_wall_axes`)  
   - Split intersections (`split_intersections`)  
   - Weld endpoints (`weld_endpoints`)  

2. **Wall Construction**:  
   - Build wall footprints (`build_wall_footprints`)  
   - Extrude walls (`extrude_walls`) to create `wall_solids`  

3. **Opening Integration**:  
   - Resolve door positions (`resolve_door_positions`) using wall network  
   - Cut openings (`cut_openings`) with resolved door positions  

4. **Room Definition**:  
   - Trace rooms (`trace_rooms`) to identify `room_boundaries`  

5. **Floor Slab Creation**:  
   - Build floor slabs (`build_floor_slabs`) using room boundaries  

6. **Final Validation**:  
   - Ensure all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are present before publication  

## Verification
Confirm all intermediate outputs are available in inventory before proceeding to final steps. Publication fails if any critical component (e.g., missing `door_positions` or unprocessed `wall_solids`) is absent.

## Constraints / Guardrails
- Single-use processing: Repeating steps voids the workflow  
- Dependency order: Wall network must precede door resolution; floor slabs require room boundaries  
- Calibration prerequisite: Requires aligned fragments (`assembled_plan`) for accurate positioning  

## Output
Complete architectural model with walls, openings, rooms, and floor slabs ready for publication.
