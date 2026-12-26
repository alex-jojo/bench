---
name: dependency-fp04-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `resolve_door_positions` must be applied to generate the required `door_positions` output for submission. The observed inventory after step 3 lacks `door_positions`, while `split_axes`, `wall_network`, and `wall_footprints` are present. The failed publication (status: `publication_rejected`) directly rules out the absence of `door_positions` as the critical missing artifact.  

**Supported Rules:**  
- **Required Output Rule:** The `door_positions` output is mandatory for successful submission (target: "Deliver the scheduled door positions in model coordinates").  
- **Processing Order Rule:** `split_intersections` and `weld_endpoints` are prerequisites for wall-related operations but do not directly generate door positions.  
- **Single-Use Processing Rule:** Repeating completed operations (e.g., `split_intersections`) is invalid, but `resolve_door_positions` was not executed.  

**Unresolved Cases:**  
- The trajectory does not include `resolve_door_positions` in its steps, leaving the necessity of this tool untested.  
- Alternative explanations for missing `door_positions` (e.g., incomplete `wall_solids` or `wall_axes`) are invalid, as `split_axes` and `wall_axes` are present.  

**Citations:**  
- Trajectory ID: `R06` (instance `FP04`).  
- Observation: `publication_rejected` after step 4, with `door_positions` absent from `available_outputs`.
