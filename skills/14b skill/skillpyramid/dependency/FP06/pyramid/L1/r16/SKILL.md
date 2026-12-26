---
name: dependency-fp06-r16
description: |
  Provisional Skill for Floor-Plan Model Completion
---

### Provisional Skill for Floor-Plan Model Completion

**Supported Rule:**  
To deliver the complete_model (room floors and walls with door openings), perform the sequence:  
1. **[reuse skill: wall-axis-network-construction | when: wall_network not present | provides: connected wall network]**  
2. **`extrude_walls`** → produces `wall_solids` (required for door positioning).  
3. **`resolve_door_positions`** → locates door coordinates using `wall_solids`.  
4. **`cut_openings`** → applies door positions to `wall_solids`, producing `walls_with_openings`.  
5. **`trace_rooms`** → identifies room boundaries for floor slab alignment.  
6. **`build_floor_slabs`** → constructs floors using room boundaries.  
7. **`publish`** → exports the deliverable only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

**Applicability:**  
- Trajectory **R16** successfully followed this sequence, achieving `task_success`.  
- Starting_stock already included `wall_footprints`, `wall_network`, and `assembled_plan`, bypassing earlier calibration/stitching steps (e.g., `stitch_sheets`, `calibrate_east_sheet`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out.  
- **Alternative Paths:** Calibration steps (`calibrate_mosaic`, `calibrate_west_sheet`) were not required here, as `metric_mosaic` was already in starting_stock.  

**Observations from R16:**  
- `process_score` incremented with each required operation (extrude_walls, cut_openings, build_floor_slabs).  
- `publish` was only called after all artifacts (`walls_with_openings`, `floor_slabs`) were confirmed.  

**Note:** This rule is provisional and context-dependent. It does not claim universality but reflects the validated dependencies in this instance.
