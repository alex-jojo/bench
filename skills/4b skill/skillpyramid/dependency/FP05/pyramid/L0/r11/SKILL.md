---
name: dependency-fp05-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `resolve_door_positions` is required to generate the required output `door_positions` in the context of this work order.  

**Observations Establish:**  
- The sequence of steps (`extract_wall_axes`, `split_intersections`, `weld_endpoints`, `resolve_door_positions`) successfully produces `door_positions` (step 4) and confirms its inclusion in `available_outputs` before publication (step 5).  
- The final `publish` action is accepted (`task_success: true`), validating that `door_positions` meets the deliverable requirements.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could alternative tools (e.g., `calibrate_mosaic` or `trace_rooms`) indirectly infer door positions without explicitly resolving them?  
- **Ruled Out:** No tool other than `resolve_door_positions` produces `door_positions` directly, as per the provided tools and outputs. The required output is explicitly tied to this step in the trajectory.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` might depend on prior steps (e.g., `wall_axes` or `wall_network`), but the trajectory confirms these dependencies are met.  
- The `assembled_plan` (from `stitch_sheets`) could theoretically provide contextual data, but the trajectory explicitly uses `resolve_door_positions` to locate openings.  

**Applicability:**  
This skill applies to work orders requiring precise model-coordinate door positions, where `resolve_door_positions` is the only tool generating the required output.
