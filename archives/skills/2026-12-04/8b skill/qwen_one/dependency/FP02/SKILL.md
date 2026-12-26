

**Skill: Wall and Door Processing Sequence**  
**Applicability**: When the target requires walls, door positions, or floor slabs, and the starting stock includes `assembled_plan` and `metric_mosaic`.  

**Rules**:  
1. **Preprocessing**:  
   - If `split_axes` or `wall_network` are not present, perform `split_intersections` → `weld_endpoints` to form a wall network.  
   - If `door_positions` is missing, resolve it via `resolve_door_positions` after ensuring wall axes and network are ready.  

2. **Target-Specific Steps**:  
   - **For walls with openings**:  
     - Build wall footprints (`build_wall_footprints`).  
     - Extrude walls to create solids (`extrude_walls`).  
     - Cut openings using resolved door positions (`cut_openings`).  
   - **For floor slabs**:  
     - Trace rooms to identify boundaries (`trace_rooms`).  
     - Build floor slabs using room boundaries (`build_floor_slabs`).  
   - **For door positions**:  
     - Ensure `door_positions` is generated via `resolve_door_positions` (no further steps required).  

3. **Finalize**:  
   - Publish the required output only after all prerequisites are met.  

**Unresolved Cases**:  
- **Dependency Conflicts**: If `wall_network` is already present but `split_axes` are missing, whether `split_intersections` is redundant.  
- **Missing Solids**: If `wall_solids` are required for `cut_openings` but not available, whether intermediate steps (e.g., `extrude_walls`) must be explicitly called.  

**Example Trajectories**:  
- **Success**: R06 (walls_with_openings) → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- **Failure**: R02 (floor_slabs) → Missing `trace_rooms` step, leading to incomplete room boundaries.  

This skill balances prerequisite checks with target-specific workflows, ensuring minimal steps while avoiding invalid sequences.