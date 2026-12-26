---
name: dependency-fp06-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes a systematic sequence of operations to construct a floor-plan model, starting with welding wall endpoints (`weld_endpoints`) to form a coherent wall network, followed by building wall footprints and extruding walls, resolving door positions, cutting openings, tracing room boundaries, and finally building floor slabs. These steps are applied in a specific order to ensure structural and spatial coherence, culminating in the `publish` action.  

**Observed Conditions:**  
- **Confirmed Workflow:** The sequence `weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` successfully generates all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`, etc.) and completes the deliverable.  
- **Resource Management:** Work units and calls are tracked, with each step reducing remaining resources as expected.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Alternative orders (e.g., calibrating fragments before stitching sheets) were not executed, though the starting stock includes `assembled_plan` and `metric_mosaic`, suggesting calibration might be redundant here.  
- **Ruled-Out:** Repeating completed operations (e.g., `weld_endpoints` after `wall_network` is already formed) would void the candidate, as per the rules.  

**Alternative Explanations:**  
- The success of this trajectory does not preclude other valid sequences (e.g., calibrating sheets first).  
- The inclusion of `split_axes` and `wall_axes` in the starting stock may imply prior geometric preparation, but their role in this workflow is not explicitly defined.  

**Applicability:**  
This skill is applicable when constructing a floor-plan model requiring structured integration of walls, doors, and rooms, with a focus on sequential, irreversible processing steps.
