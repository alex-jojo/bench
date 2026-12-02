

### Reusable Skill: Wall and Room Preparation Sequence

**Supported Rules:**  
1. **Wall Network Construction:**  
   - *Sequence:* `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions`  
   - **Applicability:** Required for all tasks involving walls, rooms, or door positions. Ensures structural integrity and spatial relationships.  
   - **Counterexamples:** Trajectory R06 failed when `build_wall_footprints` was attempted without prior wall network steps.  

2. **Conditional Wall Processing:**  
   - *Rule:* If target requires walls with openings (`walls_with_openings`), follow:  
     `build_wall_footprints` → `extrude_walls` → `cut_openings`  
   - **Applicability:** For tasks like "Wall model" (R02, R05, R18).  
   - **Counterexamples:** R02 failed due to missing `resolve_door_positions` before `cut_openings`.  

3. **Floor Slab Generation:**  
   - *Rule:* If target requires floor slabs (`floor_slabs`), follow:  
     `build_floor_slabs` after `trace_rooms`  
   - **Applicability:** For tasks like "Room floors" (R03, R15).  
   - **Counterexamples:** R08 failed due to premature `publish` without `build_floor_slabs`.  

4. **Door Position Resolution:**  
   - *Rule:* `resolve_door_positions` must precede `publish` for door-related outputs.  
   - **Applicability:** All trajectories requiring `door_positions` (R01, R07, R14).  
   - **Counterexamples:** R07 failed due to missing `resolve_door_positions` before `publish`.  

**Unresolved Cases:**  
- **R04 and R16:** Failed despite following steps, possibly due to missing intermediate outputs (e.g., `wall_solids` or `floor_slabs`).  
- **R11:** Failed during `resolve_door_positions`, suggesting dependency on prior steps not explicitly documented.  

**Key Insight:**  
The core skill is a modular sequence of wall/room processing steps, with conditional branches for specific deliverables. Success hinges on strict order and completeness of intermediate outputs.