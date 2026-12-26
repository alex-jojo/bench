---
name: sequential-processing-complete-floor-plan
description: |
  High-level workflow for assembling a complete floor-plan model through sequential operations
---

### Sequential Processing for Complete Floor-Plan Model

**Purpose**  
This skill encapsulates the standardized workflow for constructing a complete floor-plan model by sequentially executing wall processing, room definition, structural assembly, and final publication.

**When to Use**  
- When the target deliverable requires a fully assembled floor-plan model with walls, rooms, and openings  
- When starting stock includes pre-processed plan fragments (`assembled_plan`, `metric_mosaic`)  
- When sequential execution of wall/network operations is required  

**Inputs / Expected Context**  
- Pre-processed plan fragments: `assembled_plan`, `metric_mosaic`, `source_sheets`  
- Wall network precursors: `wall_axes`, `wall_network`, `wall_footprints`  
- Room definition requirements: `room_boundaries`  
- Structural components: `wall_solids`  
- Opening specifications: `door_positions`  

**Workflow**  
1. **Wall Network Construction**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints`  
   - Produces coherent wall network for structural definition  

2. **Wall and Room Definition**  
   - `build_wall_footprints` from network  
   - `extrude_walls` to create 3D wall solids  
   - `trace_rooms` to identify enclosed spaces and generate `room_boundaries`  

3. **Structural Assembly**  
   - `build_floor_slabs` using room boundaries and wall footprints  
   - `resolve_door_positions` to determine opening locations  
   - `cut_openings` to create walls with scheduled openings  

4. **Final Publication**  
   - `publish` after confirming all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present  

**Verification**  
- Confirm all intermediate outputs exist in inventory before executing dependent steps  
- Validate final publication only after all structural components are finalized  

**Constraints / Guardrails**  
- Strict sequential execution: earlier steps must complete before later dependencies  
- Cannot omit critical operations like wall extrusion or door resolution  
- Requires pre-processed plan fragments for alignment  

**Output**  
- Complete floor-plan model (`complete_model`) with walls, rooms, and openings  
- Validated through sequential artifact production and final publication
