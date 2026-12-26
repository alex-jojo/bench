---
name: dependency-fp08-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The resolution of door positions in model coordinates requires the `resolve_door_positions` tool, which generates the required output `door_positions` when the necessary inputs (e.g., wall axes, split axes, wall network) are available. This step is critical for fulfilling the target deliverable of "Door-position table" in the work order `floor-plan-FP08-training-R01`.  

**Observations:**  
- The trajectory successfully used `resolve_door_positions` (step 7) to produce `door_positions`, which was confirmed in the final inventory.  
- The tool was applied after earlier steps (e.g., `split_intersections`, `weld_endpoints`, `trace_rooms`) provided the required inputs (e.g., `split_axes`, `wall_network`).  
- The final `publish` action succeeded, validating that `door_positions` met the deliverable criteria.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `cut_openings`, `extrude_walls`) indirectly produce door positions? The trajectory does not test this, as `resolve_door_positions` is the only tool explicitly designed for this task.  
- **Ruled Out:** Tools like `calibrate_mosaic` or `stitch_sheets` do not produce `door_positions` and are irrelevant to the target.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` depends on prior steps ensuring accurate wall axes and network data.  
- The single-use rule prevents reapplying `resolve_door_positions` even if inputs persist, as it is irreversible.  

**Applicability:**  
This skill applies to work orders where the target output is `door_positions` and the required inputs (e.g., wall axes, split axes, wall network) are derived from prior steps.
