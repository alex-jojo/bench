---
name: dependency-fp12-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow
---

### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules:**  
- **Dependency Chain for Walls:**  
  `weld_endpoints` → `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`  
  *Observations (R10):* All steps in this chain were executed sequentially, producing `wall_network`, `room_boundaries`, `wall_solids`, and `walls_with_openings` required for the deliverable.  

- **Floor Slab Integration:**  
  `build_floor_slabs` must follow `trace_rooms` to ensure room boundaries are defined before slab creation.  
  *Observations (R10):* `floor_slabs` was generated after `room_boundaries` (step 3).  

- **Publication Trigger:**  
  `publish` is valid only when `floor_slabs` and `walls_with_openings` are confirmed.  
  *Observations (R10):* Submission occurred after all required outputs were present (step 8).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Reordering `trace_rooms` and `weld_endpoints` (dependency order not validated).  
- **Ruled Out:** Need for `calibrate_east_sheet`/`calibrate_west_sheet` (starting_stock already included `metric_mosaic`, implying calibration was precompleted).  

**Alternative Explanations:**  
- `stitch_sheets` or `split_intersections` might be bypassed if `assembled_plan` is prevalidated (not tested here).  
- `extrude_walls` could theoretically precede `resolve_door_positions` if door coordinates are model-independent (not confirmed).  

**Caveat:** This trajectory does not confirm universal dependencies—only the specific sequence that succeeded here.
