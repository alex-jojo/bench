---
name: dependency-fp12-r07
description: |
  Provisional Skill: Resolve Door Positions After Wall Network Construction
---

### Provisional Skill: Resolve Door Positions After Wall Network Construction

**Supported Rule**:  
To deliver `door_positions`, the `resolve_door_positions` tool must be executed **after** generating a `wall_network` (via `weld_endpoints`) and `room_boundaries` (via `trace_rooms`). These prerequisites establish spatial context for locating openings.

**Applicability**:  
- Observed in trajectory **R07**: Steps included `split_intersections`, `weld_endpoints` (producing `wall_network`), and `trace_rooms` (producing `room_boundaries`), but **`resolve_door_positions` was omitted**, leading to a missing `door_positions` output when attempting publication.  
- The `inspect` tool confirms that `door_positions` is not derivable from `assembled_plan`, `metric_mosaic`, or intermediate axes/split data alone.

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` require `wall_solids` (not present in starting_stock) or `door_positions`-specific input metadata?  
- **Evidence rules out**: `door_positions` cannot be generated without explicitly invoking `resolve_door_positions`, as no other tool produces it.  

**Action Plan**:  
1. After `weld_endpoints` (for `wall_network`) and `trace_rooms` (for `room_boundaries`), **invoke `resolve_door_positions`** to generate `door_positions`.  
2. Confirm `door_positions` is in `available_outputs` before using `publish`.  

**Trajectory Reference**:  
- **R07**: Failed publication due to missing `door_positions` despite completing `wall_network` and `room_boundaries`.
