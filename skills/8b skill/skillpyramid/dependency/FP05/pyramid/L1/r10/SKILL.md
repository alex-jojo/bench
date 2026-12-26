---
name: dependency-fp05-r10
description: |
  Provisional Skill: **Cutting Openings Requires Resolving Door Positions First**
---

### Provisional Skill: **Cutting Openings Requires Resolving Door Positions First**

#### **Supported Rules**  
1. **Dependency Chain**: `[reuse skill: construct-wall-network | when: wall_network is needed | provides: wall_network]` → `resolve_door_positions` → `cut_openings`  
   - The `cut_openings` tool requires `door_positions` as an input (implicit from tool descriptions).  
   - Trajectory R10 failed to produce `walls_with_openings` because `cut_openings` was never executed, which now depends on the prerequisite `wall_network` from `construct-wall-network`.  

2. **Observation-Based Rule**:  
   - The `trace_rooms` step (step 5) failed with a `candidate_void` error, but this does not directly explain the absence of `walls_with_openings`.  
   - The inventory after step 4 (step 5’s pre-condition) lacked `door_positions` or `walls_with_openings`, confirming the missing dependency.  

#### **Unresolved Cases**  
- **Alternative Explanation**: Could `resolve_door_positions` have been completed earlier but omitted from the inventory?  
  - The available_outputs after step 4 do not include `door_positions`, ruling this out.  
- **Tool Order Ambiguity**: Could `cut_openings` have been executed before `resolve_door_positions`?  
  - No, as `cut_openings` depends on `door_positions` (explicit in tool descriptions).  

#### **Applicability**  
This rule applies to instances where the target output is `walls_with_openings` and the inventory lacks `door_positions` or `cut_openings`. It does **not** apply to cases where door positions are already resolved or where openings are cut via alternative methods (e.g., manual adjustments).  

#### **Citation**  
Trajectory ID: `R10` (failed to produce `walls_with_openings` due to missing `cut_openings` and `door_positions`). Observations confirm `door_positions` was never generated.
