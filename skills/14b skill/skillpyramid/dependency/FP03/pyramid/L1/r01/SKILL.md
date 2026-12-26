---
name: dependency-fp03-r01
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver room floor slabs (`floor_slabs`), **calibrate both drawing fragments** (east/west sheets), **stitch them into an assembled plan**, then **process wall geometry** (extract axes → split intersections → weld endpoints), and finally **reuse the shared room boundary tracing operation**. Submission requires confirming `floor_slabs` in inventory.

**Applicability:**  
- **Required dependencies** (observed in trajectory R01):  
  `calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries] → `build_floor_slabs` → `publish`.  
  Starting stock must include `east_metric` and `source_sheets` (as in R01).  

- **Inventory checks**:  
  `assembled_plan` (from stitching) is required for wall-axis extraction. `wall_network` (from welding) enables room boundary tracing via the shared operation.  

**Unresolved Cases:**  
- **Untested possibility**: Could `calibrate_east_sheet` be skipped if `east_metric` is already in starting stock? (Not ruled out here; R01 assumed `east_metric` was pre-existing.)  
- **Alternative paths**: Could `split_intersections` and `weld_endpoints` be reordered? (Evidence does not test this; R01 followed the observed sequence.)  

**Constraints:**  
- Repeating operations (e.g., re-calibrating sheets) voids the candidate.  
- Submission must wait until `floor_slabs` is confirmed (as in step 8 of R01).  

**Observations from R01:**  
- All steps earned reward 1, confirming the sequence's validity for this instance.  
- Work units decreased incrementally with each operation, aligning with single-use processing rules.  

**Note:** This rule applies to the specific deliverable `floor_slabs` and may not generalize to other tasks (e.g., calibrating mosaics or cutting openings).
