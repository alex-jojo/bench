---
name: floor-plan-construction-workflow
description: |
  A structured sequence for assembling floor plans through modular, reusable operations
---

### Skill: Floor-Plan Construction Workflow

**Purpose**  
Orchestrate sequential processing to construct complete floor plans by integrating wall networks, room boundaries, structural bases, and wall openings.

**When to Use**  
- When the target deliverable requires room floors, walls with openings, and calibrated assemblies  
- When starting inventory includes `assembled_plan`, `metric_mosaic`, and foundational wall/room data  

**Inputs / Expected Context**  
- Preexisting `assembled_plan` and `metric_mosaic` for alignment  
- Available `wall_network`, `split_axes`, and `wall_axes` for structural decomposition  
- Required outputs: `room_boundaries`, `floor_slabs`, `wall_solids`, `walls_with_openings`  

**Workflow**  
1. **Wall Network Formation**  
   - Execute `weld_endpoints` and `split_intersections` to create `wall_network`  
   - Use `extract_wall_axes` to derive `wall_axes` for axis alignment  

2. **Room Boundary Identification**  
   - Apply `trace_rooms` to generate `room_boundaries` from `wall_network`  

3. **Structural Base Creation**  
   - Build floor slabs via `build_floor_slabs` using `room_boundaries`  
   - Construct wall footprints with `build_wall_footprints` for extrusion  

4. **Wall Extrusion and Openings**  
   - Extrude walls into solids using `extrude_walls` to produce `wall_solids`  
   - Resolve door positions with `resolve_door_positions` to generate `door_positions`  
   - Cut openings in walls via `cut_openings` to create `walls_with_openings`  

5. **Final Publication**  
   - Validate inventory contains all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`)  
   - Execute `publish` to deliver the complete model  

**Verification**  
- Confirm all intermediate outputs (e.g., `wall_network`, `room_boundaries`) are present  
- Ensure final deliverable (`complete_model`) is in the inventory before submission  

**Constraints / Guardrails**  
- Steps must follow strict order: wall network → room boundaries → structural bases → openings  
- Cannot omit critical operations like `resolve_door_positions` or `cut_openings` for openings  
- Starting inventory must include calibration artifacts (`assembled_plan`, `metric_mosaic`)  

**Output**  
A validated floor plan model with room floors, full-height walls, and scheduled door openings ready for publication.
