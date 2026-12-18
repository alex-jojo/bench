---
name: sequential-processing-complete-model-assembly
description: |
  High-level workflow for assembling complete architectural models through sequential processing of walls, rooms, and openings
---

### Sequential Processing for Complete Model Assembly

**Purpose**  
Orchestrate the systematic creation of architectural models by executing prerequisite steps in a defined order to ensure structural integrity and completeness.

**When to Use**  
This pattern applies when assembling models requiring wall extrusion, room tracing, door positioning, and floor slab construction as core components of the deliverable.

**Inputs / Expected Context**  
- Pre-calibrated plan fragments (`assembled_plan`, `east_metric`, `west_metric`)  
- Wall network foundation (`wall_network`, `split_axes`, `weld_endpoints`)  
- Room boundary definitions (`room_boundaries`, `trace_rooms`)  
- Wall solids (`wall_solids`, `extrude_walls`)  

**Workflow**  
1. **Wall Preparation**  
   - Extrude wall footprints to create full-height solids (`extrude_walls`)  
   - Resolve door positions using wall networks and room boundaries (`resolve_door_positions`)  

2. **Opening Integration**  
   - Cut openings in wall solids based on resolved door positions (`cut_openings`)  
   - Validate walls_with_openings as a prerequisite for final assembly  

3. **Floor Integration**  
   - Trace room boundaries to define floor slab geometry (`trace_rooms`)  
   - Construct floor slabs aligned with room boundaries (`build_floor_slabs`)  

4. **Final Assembly**  
   - Ensure all components (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are available  
   - Publish the complete model only after full dependency resolution  

**Verification**  
Confirm intermediate outputs are produced in sequence:  
- `wall_solids` → `door_positions` → `walls_with_openings`  
- `room_boundaries` → `floor_slabs`  
- All required artifacts must be present before `publish`  

**Constraints / Guardrails**  
- Steps must execute in strict sequence; skipping prerequisites voids the candidate  
- Calibration (`stitch_sheets`, `calibrate_east_sheet`) is required if `assembled_plan` is not pre-calibrated  
- `resolve_door_positions` depends on both `wall_network` and `room_boundaries`  

**Output**  
A complete architectural model with walls, openings, and floor slabs ready for publication.
