---
name: dependency-fp08-r16
description: |
  Provisional Skill: Constructing a Complete Floor-Plan Model
---

### Provisional Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules:**  
1. **Sequential Dependency:** To achieve the `complete_model` deliverable, the following operations must be executed in this order:  
   - `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
   - This sequence ensures wall solids (`wall_solids`) are available for room boundary tracing (`room_boundaries`), floor slabs (`floor_slabs`) are built, door positions (`door_positions`) are resolved, and openings are cut (`walls_with_openings`) before final publication.  

2. **Intermediate Outputs as Prerequisites:**  
   - `wall_solids` (from `extrude_walls`) is required for `trace_rooms` and subsequent steps.  
   - `room_boundaries` (from `trace_rooms`) and `floor_slabs` (from `build_floor_slabs`) are critical for validating the completeness of the model.  
   - `door_positions` (from `resolve_door_positions`) and `walls_with_openings` (from `cut_openings`) are necessary for the final `complete_model`.  

**Applicability:**  
This workflow applies to instances where the starting stock includes `assembled_plan`, `metric_mosaic`, `wall_axes`, `wall_network`, and `wall_footprints` (as in trajectory R16). It assumes the target deliverable requires full-height walls, room boundaries, floor slabs, and door openings.  

**Unresolved Cases:**  
- **Alternative Sequences:** A different order (e.g., building floors before extruding walls) might fail due to missing dependencies (e.g., `wall_solids` required for `trace_rooms`). However, this trajectory does not test such alternatives.  
- **Variability in Inputs:** If starting stock lacks `wall_network` or `split_axes`, the workflow might require additional steps (e.g., `weld_endpoints` or `split_intersections`), which are not tested here.  

**Citations:**  
- Trajectory R16 shows all steps succeed with the stated order, achieving a `process_score` of 1.0 and `task_success`: `true`.  
- Observations confirm each step’s output is critical for the next (e.g., `wall_solids` enables `trace_rooms`, and `door_positions` enables `cut_openings`).  

**Note:** This skill is provisional and applies only to the conditions observed in R16. Other workflows may require adjustments based on differing starting stocks or deliverable requirements.
