---
name: dependency-fp11-r12
description: |
  Skill: Resolving Door Positions Requires Wall Network Construction
---

### Skill: Resolving Door Positions Requires Wall Network Construction  
**Supported Rules**:  
- **Sequence Dependency**: `resolve_door_positions` (delivering `door_positions`) is only valid after `split_intersections` and `weld_endpoints` produce `split_axes` and `wall_network`.  
- **Inventory Prerequisite**: The `wall_network` must exist in the inventory to enable `resolve_door_positions`.  
- **Observation**: Trajectory `R12` confirms that `door_positions` became available after `split_intersections` (Step 2) and `weld_endpoints` (Step 3) completed, with no prior `door_positions` in the starting stock.  

**Unresolved Cases**:  
- **Alternative Path**: Could `resolve_door_positions` succeed without `trace_rooms` (Step 4)? The trajectory includes `trace_rooms` but does not test its necessity.  
- **Tool Redundancy**: The absence of `extrude_walls` or `cut_openings` in the sequence suggests door positions might be resolved from 2D axes alone, but this remains untested.  

**Caveat**: This sequence works for the recorded conditions, but cannot be generalized as an "always" rule. Other workflows might require additional steps (e.g., room boundaries) for door position accuracy.  

**Cited Evidence**:  
- Trajectory `R12` (Steps 2–5): `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` produced `door_positions` successfully.  
- No prior `door_positions` in `starting_stock` ("source_sheets", "assembled_plan", etc., were available but not the target output).
