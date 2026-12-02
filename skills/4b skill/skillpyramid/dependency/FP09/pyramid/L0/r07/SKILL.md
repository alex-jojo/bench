---
name: dependency-fp09-r07
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `door_positions` must be explicitly generated via the `resolve_door_positions` tool to satisfy the work order's target.  

**Observations Establish:**  
- The trajectory includes `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but **never invokes `resolve_door_positions`**, which is the only tool that produces `door_positions`.  
- The final `publish` action was **rejected** because `door_positions` was not in the confirmed inventory, confirming that this output is **not automatically generated** by prior steps.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Whether `door_positions` could be derived indirectly (e.g., from `wall_axes` or `split_axes` without explicit resolution).  
- **Ruled Out:** The evidence confirms `door_positions` is not a byproduct of earlier steps, as it is not in `available_outputs` after step 4.  

**Alternative Explanations:**  
- The work order might require `door_positions` to be inferred from `wall_solids` or `walls_with_openings`, but these outputs are not present in the trajectory’s confirmed inventory.  
- The `resolve_door_positions` tool may have been skipped due to resource constraints (e.g., work units) or misordering, but the trajectory’s `remaining_work_units` (8) suggest sufficient capacity.  

**Applicability:**  
- `resolve_door_positions` must be called **before publication** to generate `door_positions`, as it is the sole tool producing this output.  
- The failure to invoke this tool in the trajectory directly causes the `publish` rejection.
