---
name: dependency-fp09-r12
description: |
  **Skill:**
---

**Skill:**  
The sequence of processing steps—`extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `resolve_door_positions`—is required to generate `door_positions` in model coordinates when `assembled_plan`, `east_metric`, and `west_metric` are available.  

**Observations:**  
- **Confirmed:** `door_positions` was successfully produced via `resolve_door_positions` (step 4) after earlier steps (steps 1–3) completed without failure.  
- **Rules out:** Repeating prior steps (e.g., `extract_wall_axes` again) or skipping `split_intersections` would void the candidate, as processing is single-use and irreversible.  
- **Unresolved:** Alternative paths (e.g., using `calibrate_mosaic` or `trace_rooms` instead of `split_intersections`) could theoretically yield `door_positions`, but no evidence confirms this.  

**Applicability:**  
This skill applies when `assembled_plan`, `east_metric`, and `west_metric` are in the inventory, and the target is `door_positions`. The trajectory confirms that the specified steps are sufficient to achieve the goal.  

**Trajectory ID:** R12  
**Key Output:** `door_positions` (step 4)  
**Work Units Consumed:** 12 (initial: 12 → final: 8).
