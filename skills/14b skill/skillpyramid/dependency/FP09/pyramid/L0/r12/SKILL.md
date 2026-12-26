---
name: dependency-fp09-r12
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
When the target is to deliver *door_positions* and the inventory includes `assembled_plan` (from stitched fragments), the required workflow is:  
1. **Extract wall axes** (`extract_wall_axes`) to define initial wall lines.  
2. **Split intersections** (`split_intersections`) to handle crossings/junctions.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence succeeded in trajectory **R12** with starting_stock containing `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`. The pre-existing assembled plan eliminated the need for `stitch_sheets`, and the focus on door positions avoided steps like `build_wall_footprints` or `calibrate_mosaic`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:**  
  - No need to calibrate individual fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) since `east_metric` and `west_metric` were already present.  
  - No need to build physical walls (`extrude_walls`, `cut_openings`) as the task focused on coordinate resolution, not geometry creation.  

- **Untested possibilities:**  
  - Whether `split_intersections` could be skipped if walls had no crossings (not applicable here).  
  - Whether `trace_rooms` or `build_floor_slabs` might indirectly aid door positioning in other configurations.  

**Limitations:**  
This single example does not confirm that the workflow is universally required for *door_positions*. Alternative paths (e.g., using `calibrate_mosaic` first) remain plausible in cases where fragment alignment is unverified.
