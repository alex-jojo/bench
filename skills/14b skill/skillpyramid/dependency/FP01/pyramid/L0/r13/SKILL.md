---
name: dependency-fp01-r13
description: |
  Provisional Skill: Resolve Door Positions for Scheduled Openings
---

### Provisional Skill: Resolve Door Positions for Scheduled Openings

**Supported Rule**:  
To deliver door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool must be executed **after** establishing a wall network (`wall_network`). This step is required to locate scheduled openings in model coordinates, as demonstrated by the failure in trajectory `R13` where `publish` was rejected due to missing `door_positions`.

**Applicability**:  
- **Observations**: In trajectory `R13`, the steps `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints` were completed, producing `wall_network` (step 3). However, `resolve_door_positions` was never invoked, and `door_positions` were absent from `available_outputs` when `publish` was called (step 5).  
- **Evidence Rules Out**: The existing workflow (axes extraction, splitting, welding, and footprint building) does not generate `door_positions`. The publication failure confirms that `resolve_door_positions` is a missing dependency for the deliverable.  
- **Untested Possibility**: Alternative workflows (e.g., calibrating fragments or extruding walls) may not contribute to `door_positions` but were not explored in this instance.

**Unresolved Cases**:  
A single trajectory cannot confirm whether `resolve_door_positions` always depends on `wall_network` or if other prerequisites (e.g., `wall_solids`, `room_boundaries`) might also be valid. Future tasks should verify if `resolve_door_positions` requires `wall_network` or if `door_positions` can be derived from other intermediate outputs.  

**Action Plan**:  
1. After generating `wall_network` (via `weld_endpoints`), invoke `resolve_door_positions` to produce `door_positions`.  
2. Confirm `door_positions` is in `available_outputs` before calling `publish`.  

**Cited Trajectory**:  
- `R13`: Failed due to missing `door_positions` after completing `wall_network` but skipping `resolve_door_positions`.
