---
name: dependency-fp02-r04
description: |
  Provisional Skill: Floor Plan Completion Workflow with Atomic Wall Fabrication
---

### Provisional Skill: Floor Plan Completion Workflow with Atomic Wall Fabrication

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **build_floor_slabs** must be executed after establishing room boundaries via **trace_rooms**, and **walls_with_openings** must be generated via [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings].  

**Applicability:**  
- Observed in trajectory R04:  
  - `trace_rooms` (step 3) produced `room_boundaries`, followed by `build_floor_slabs` (step 4) to create `floor_slabs`.  
  - Missing `build_wall_footprints` prevented execution of `generate-walls-with-openings`, leaving `walls_with_openings` unproduced.  
  - Submission failed because `walls_with_openings` (required for `complete_model`) was never generated.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `build_wall_footprints` could have been executed earlier (e.g., before `trace_rooms`) to enable `generate-walls-with-openings`.  
- **Ruled Out:** The assumption that `floor_slabs` alone suffices for `complete_model` (submission failed despite `floor_slabs` being present).  

**Alternative Explanations:**  
- Missing `build_wall_footprints` likely stems from misinterpreting dependencies (e.g., assuming `wall_network`/`wall_axes` directly enable wall generation).  
- `generate-walls-with-openings` requires `wall_footprints` as input; it does not produce `walls_with_openings` without this prerequisite.  

**Trajectory Evidence:**  
- R04 steps 1–4 confirm `wall_network` and `door_positions` are insufficient for publication.  
- The failed `publish` (step 5) validates that `walls_with_openings` is a required artifact not achieved in this instance.
