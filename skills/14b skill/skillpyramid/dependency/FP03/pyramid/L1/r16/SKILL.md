---
name: dependency-fp03-r16
description: |
  Provisional Skill: Wall Model with Openings (with Reused Room Boundary Tracing)
---

### Provisional Skill: Wall Model with Openings (with Reused Room Boundary Tracing)

**Supported Rule**:  
To deliver `walls_with_openings`, perform the following sequence:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational geometry.  
2. **Extrude walls** (`extrude_walls`) to create full-height solids.  
3. **[reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]**  
4. **Resolve door positions** (`resolve_door_positions`) to map openings in model coordinates.  
5. **Cut openings** (`cut_openings`) using the resolved positions to finalize the wall structure.  
6. **Publish** the result once `walls_with_openings` is confirmed in inventory.  

**Applicability**:  
- This sequence was validated in trajectory **R16** (observed steps 1–5).  
- Starting stock included `wall_network` and `split_axes`, but `walls_with_openings` was missing, requiring the above steps.  
- The order ensures dependencies are met: `extrude_walls` requires `wall_footprints`, and `cut_openings` depends on `wall_solids` and `door_positions`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out; depends on whether door data is static.)  
- **Evidence rules out**: Reusing `wall_solids` from prior steps (trajectory explicitly built them via `extrude_walls`).  

**Alternative Explanations**:  
- If `door_positions` were precomputed in starting stock, `resolve_door_positions` could be skipped.  
- Other paths (e.g., using `stitch_sheets` or `calibrate_mosaic`) are unrelated to this deliverable.  

**Observation**:  
Trajectory R16 confirmed that the sequence completes the task with 5 steps and 12 work units. No conflicts arose from reusing `wall_network` or `split_axes` from starting stock.
