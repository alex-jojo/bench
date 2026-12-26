---
name: dependency-fp09-r15
description: |
  Provisional Skill: Resolve Door Positions After Wall Network Construction
---

### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** the `wall_network` is confirmed in the inventory. This step depends on prior completion of `split_intersections` and `weld_endpoints` to ensure wall connectivity.

**Applicability**:  
- **Required Dependency**: `wall_network` (produced by `weld_endpoints`) is a prerequisite for `resolve_door_positions`.  
- **Observations from R15**:  
  - The trajectory failed because `door_positions` was never generated.  
  - `resolve_door_positions` was not called, even though `wall_network` was available after step 2.  
  - The submission attempt in step 6 failed due to missing `door_positions`.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if door positions are implicitly derived from `assembled_plan` or `source_sheets`?  
- **Evidence-Ruled-Out Possibility**: The trajectory confirms that `resolve_door_positions` is necessary to generate `door_positions`; no alternative path to this output is observed.  

**Action Plan**:  
1. Execute `split_intersections` → `weld_endpoints` to build `wall_network`.  
2. Call `resolve_door_positions` immediately after `wall_network` is confirmed.  
3. Submit via `publish` once `door_positions` is in inventory.  

**Caveat**: A single trajectory cannot confirm universal dependencies. Alternative workflows (e.g., using `cut_openings` or `extrude_walls` first) remain untested.
