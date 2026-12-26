---
name: dependency-fp12-r10
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Assemble Plan and Calibrate Mosaic First:** The trajectory begins with `assembled_plan` (from `stitch_sheets`) and `metric_mosaic` (from `calibrate_mosaic`), which are prerequisites for subsequent steps. These outputs are explicitly listed in the starting stock, indicating they are foundational.  
2. **Weld Endpoints Before Tracing Rooms:** The `weld_endpoints` tool produces `wall_network`, which is required for `trace_rooms` to generate `room_boundaries`. This sequence is critical for defining room boundaries.  
3. **Build Floors and Walls Sequentially:** `build_floor_slabs` (floors) and `build_wall_footprints` (walls) are executed before `extrude_walls` to generate `wall_solids`, ensuring structural components are in place before extrusion.  
4. **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` produces `door_positions`, which are necessary for `cut_openings` to create `walls_with_openings`. This ensures openings align with scheduled door locations.  
5. **Final Publication Requires All Artifacts:** The `publish` tool depends on `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` being present in the inventory.  

**Applicability:**  
This sequence is valid for the given instance (trajectory R10) and aligns with the required output `complete_model`. The steps are interdependent, and their order is inferred from the trajectory’s success.  

**Unresolved Cases:**  
- **Alternative Order for Wall Extrusion:** Could `extrude_walls` be performed earlier if wall footprints were not explicitly built? The evidence does not rule this out, but the trajectory’s success supports the observed sequence.  
- **Redundancy of Split Axes:** `split_axes` (from starting stock) is unused in the final deliverable. Its presence does not invalidate other sequences but is not critical here.  

**Citations:**  
- Trajectory R10’s success confirms the sequence’s validity.  
- The `process_score` increments linearly with each step, indicating no skipped dependencies.  

**Note:** This skill is context-specific to the instance and does not establish universal rules. Other trajectories may vary based on starting stock or required outputs.
