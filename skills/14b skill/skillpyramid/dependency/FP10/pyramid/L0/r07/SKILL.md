---
name: dependency-fp10-r07
description: |
  Provisional Skill: Resolve Door Positions After Wall Network Construction
---

### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule:**  
To generate the required `door_positions` output, the `resolve_door_positions` tool must be executed **after** the `wall_network` is confirmed in the inventory. This is inferred from the trajectory where `wall_network` was produced in step 2 (via `weld_endpoints`), but `resolve_door_positions` was never called, leading to a failed submission attempt when `door_positions` were missing.

**Applicability:**  
- **Prerequisite:** `wall_network` must be in the inventory (produced by `weld_endpoints` or equivalent).  
- **Action:** Execute `resolve_door_positions` to generate `door_positions`.  
- **Outcome:** `door_positions` becomes available for submission via `publish`.

**Unresolved Cases:**  
- The trajectory does not confirm whether `resolve_door_positions` requires additional inputs (e.g., `wall_solids`, `room_boundaries`) beyond `wall_network`.  
- Alternative paths (e.g., using `extrude_walls` → `cut_openings` → `resolve_door_positions`) remain untested.  

**Evidence:**  
- Trajectory **R07** failed submission because `door_positions` were absent despite `wall_network` being available.  
- No prior execution of `resolve_door_positions` is recorded in the steps.  

**Alternative Explanations:**  
- The tool `resolve_door_positions` might depend on `wall_solids` (produced by `extrude_walls`), which was not used in this trajectory.  
- The `door_positions` output might also require calibration data (e.g., `metric_mosaic`), but this is speculative.  

**Conclusion:**  
The trajectory establishes that `resolve_door_positions` is necessary for `door_positions`, but its full input dependencies remain unverified. Future tasks should prioritize calling `resolve_door_positions` after confirming `wall_network` to avoid submission failure.
