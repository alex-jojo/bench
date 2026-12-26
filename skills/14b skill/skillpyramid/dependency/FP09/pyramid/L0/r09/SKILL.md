---
name: dependency-fp09-r09
description: |
  Provisional Skill for Floor-Plan Model Completion
---

### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver a complete floor-plan model with rooms and door openings, **trace_rooms** must first define room boundaries, followed by **build_floor_slabs**, **build_wall_footprints**, **extrude_walls**, and **cut_openings** to generate all required components. Final publication succeeds only when all artifacts (`floor_slabs`, `walls_with_openings`, and existing starting_stock items) are confirmed.

**Applicability:**  
- Observed in trajectory **R09**, where sequential execution of these steps (with no repeated or missing inputs) achieved `task_success`.  
- Starting_stock included `assembled_plan`, `door_positions`, and calibration metrics, but required outputs like `floor_slabs` and `walls_with_openings` were explicitly built in order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` or `cut_openings` be reordered with other steps (e.g., after `stitch_sheets`)? The evidence does not rule this out.  
- **Ruled Out:** Repeating completed operations (e.g., re-running `build_floor_slabs`) permanently voids the candidate, as per the rules.  

**Alternative Explanations:**  
The trajectory assumes `trace_rooms` is prerequisites for floor slabs, but dependencies between `wall_network`/`wall_axes` and `extrude_walls` remain unverified. Other sequences might work if starting_stock differs.  

Cite: Trajectory **R09** confirms this workflow, but single-example limitations prevent generalizing to all cases.
