---
name: dependency-fp08-r05
description: |
  Provisional Skill: Wall Model Assembly with Openings
---

### Provisional Skill: Wall Model Assembly with Openings

**Supported Rule**:  
To deliver `walls_with_openings`, execute the sequence:  
1. **[reuse skill: wall-network-and-room-boundary-generation | when: wall_axes and split_axes available | provides: wall_network and room_boundaries]**  
2. **`build_wall_footprints`** (using `wall_network`) → produces `wall_footprints`  
3. **`extrude_walls`** (on `wall_footprints`) → produces `wall_solids`  
4. **`resolve_door_positions`** (to locate openings) → produces `door_positions`  
5. **`cut_openings`** (on `wall_solids` with `door_positions`) → produces `walls_with_openings`  
6. **`publish`** (when `walls_with_openings` is confirmed).  

**Applicability**:  
- Starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`, and `split_axes` (from trajectory R05).  
- `wall_network` (from shared skill) is required to generate `wall_footprints` for `extrude_walls`.  
- `resolve_door_positions` must precede `cut_openings` to define openings.  

**Unresolved Cases**:  
- **Untested**: Whether `room_boundaries` (produced by shared skill) is optional or redundant here.  
- **Evidence Rules Out**:  
  - Reusing `wall_axes` directly without shared skill processing fails (trajectory R05 voids candidate if skipped).  
  - `calibrate_east_sheet`/`calibrate_west_sheet` are unnecessary here (starting stock includes `metric_mosaic`).  

**Alternative Explanations**:  
- `build_floor_slabs` (producing `floor_slabs`) is unused in R05 but might be optional for this task.  
- `stitch_sheets` is not required since `assembled_plan` is already in starting stock.  

**Trajectory Reference**:  
- R05 successfully used the above sequence with 6 steps and 1 publication call (shared skill replaces steps 1-3).  
- Repeating or reordering steps (e.g., skipping `room_boundaries`) does not invalidate the rule but may add unnecessary calls.
