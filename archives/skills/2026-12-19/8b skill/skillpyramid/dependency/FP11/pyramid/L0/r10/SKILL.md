---
name: dependency-fp11-r10
description: |
  Provisional Skill: Sequential Processing for Complete Model Assembly
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Wall Footprints → Wall Solids → Openings:** Building wall footprints (`build_wall_footprints`) must precede extruding walls (`extrude_walls`) to generate wall solids, which are required for cutting openings (`cut_openings`).  
   - *Observation:* Trajectory R10 successfully uses `build_wall_footprints` (Step 1) → `extrude_walls` (Step 2) → `cut_openings` (Step 4), confirming this dependency.  
2. **Door Position Resolution:** Resolving door positions (`resolve_door_positions`) must occur before cutting openings to define opening locations.  
   - *Observation:* Step 3 (`resolve_door_positions`) precedes Step 4 (`cut_openings`), aligning with the observed workflow.  
3. **Final Publication:** The `publish` tool requires all artifacts (e.g., `walls_with_openings`, `floor_slabs`, `assembled_plan`) to be present in the inventory.  
   - *Observation:* Step 5 (`publish`) is executed only after all required outputs (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Orderings:** While the sequence in R10 works, other valid orders (e.g., `split_intersections` before `extrude_walls`) might exist but are untested.  
- **Tool Redundancy:** Tools like `trace_rooms` or `calibrate_mosaic` are in the starting stock but not used in R10. Their necessity depends on unobserved conditions.  

**Citations:**  
- Trajectory R10 (successful publication) validates the sequence: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- No failures or irreversibles in steps rule out this path, but other paths remain plausible.  

**Applicability:** This skill applies to instances where wall solids and door openings are critical, but not to cases requiring room boundary tracing or mosaic calibration.
