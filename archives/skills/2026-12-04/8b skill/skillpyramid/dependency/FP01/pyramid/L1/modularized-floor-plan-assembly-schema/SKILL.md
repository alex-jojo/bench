---
name: modularized-floor-plan-assembly-schema
description: |
  High-level workflow for assembling floor plans through sequential calibration, wall network creation, extrusion, and room/floor construction.
---

### Modularized Floor-Plan Assembly Schema

**Purpose**  
Define a structured sequence for assembling floor plans through modularized dependency chains, ensuring all required artifacts are generated in the correct order.

**When to Use**  
Apply this schema when assembling floor plans requiring calibration, wall networks, extrusion, door positioning, room tracing, and floor slab construction. Valid for workflows with starting_stock including source sheets, metric fragments, and wall axes.

**Inputs / Expected Context**  
- Starting stock: `source_sheets`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`  
- Required deliverables: `walls_with_openings`, `floor_slabs`, `room_boundaries`, `door_positions`  

**Workflow**  
1. **Calibration & Assembly**  
   - Calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`)  
   - Stitch sheets into an assembled plan (`stitch_sheets`)  

2. **Wall Network Construction**  
   - Extract wall axes (`extract_wall_axes`)  
   - Split intersections (`split_intersections`)  
   - Weld endpoints into a coherent network (`weld_endpoints`)  

3. **Extrusion & Door Positioning**  
   - Extrude walls from footprints (`extrude_walls`)  
   - Resolve door positions using wall solids (`resolve_door_positions`)  

4. **Openings & Room Boundaries**  
   - Cut openings in walls using door positions (`cut_openings`)  
   - Trace enclosed rooms from wall networks (`trace_rooms`)  

5. **Floor Slab Construction**  
   - Build floor slabs using room boundaries and wall networks (`build_floor_slabs`)  

**Verification**  
Confirm all intermediate outputs (`wall_network`, `wall_solids`, `door_positions`, `room_boundaries`) are present before proceeding to the next step. Final validation requires `floor_slabs` and `walls_with_openings` in the inventory.

**Constraints / Guardrails**  
- **Order Sensitivity**: Steps must follow the sequence to avoid dependency violations (e.g., `resolve_door_positions` requires `wall_solids`).  
- **Irreversible Failures**: Missing artifacts (e.g., `floor_slabs`) will invalidate publication.  
- **Modularity**: Individual steps (e.g., calibration, door positioning) can be reused across workflows but must adhere to this schema’s dependency hierarchy.  

**Output**  
- Final deliverables: `floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`  
- Validated inventory with all required artifacts for model completion.
