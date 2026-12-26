---
name: dependency-fp03-r17
description: |
  Skill: Cut openings requires door positions and wall solids with room boundaries
---

### Skill: Cut Openings Requires Door Positions and Wall Solids with Room Boundaries

**Supported Rules:**  
1. **Dependency Chain:**  
   - `cut_openings` requires `door_positions` and `wall_solids` as inputs.  
   - `resolve_door_positions` must be executed before `cut_openings` to locate openings.  
   - `extrude_walls` (producing `wall_solids`) must precede `cut_openings`.  
   - `trace_rooms` must be executed before `resolve_door_positions` to define room boundaries for door placement context.  

**Applicability:**  
- Valid in cases where the target output is `walls_with_openings`, and the inventory includes `wall_solids` but not `door_positions`.  
- Applicable when the workflow skips `resolve_door_positions`, leading to missing `walls_with_openings` at submission.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `door_positions` are implicitly derived from `assembled_plan` or `wall_network` (e.g., via unlisted tools), `resolve_door_positions` might be redundant. However, the trajectory **R17** explicitly lacks `door_positions` in the inventory before `cut_openings`, ruling out this possibility in this instance.  

**Evidence:**  
- Trajectory **R17** fails because `walls_with_openings` is missing. The inventory after step 7 includes `wall_solids` but not `door_positions`, confirming `resolve_door_positions` was omitted.  
- The publication rejection confirms the required output was absent, validating the dependency chain.  

**Provisional Rule:**  
`cut_openings` **must** follow `trace_rooms` → `resolve_door_positions` → `extrude_walls` to produce `walls_with_openings`. Skipping `resolve_door_positions` invalidates the workflow.  

**Caveat:**  
A single instance (R17) cannot confirm this rule universally. Alternative workflows (e.g., deriving door positions from `assembled_plan`) might exist but are not validated here.

[reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries]
