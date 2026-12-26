---
name: dependency-fp01-r12
description: |
  Provisional Skill: Sequential Processing for Floor Slab Generation
---

### Provisional Skill: Sequential Processing for Floor Slab Generation  
**Supported Rules:**  
1. **Dependent Ordering:** To generate `floor_slabs`, the following sequence is required:  
   `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`.  
   Each step’s output is a prerequisite for the next (e.g., `wall_axes` → `split_axes` → `wall_network` → `room_boundaries`).  
2. **Publication Trigger:** `publish` is valid only when `floor_slabs` is in the inventory and all prior steps are completed.  

**Applicability:**  
This sequence is applicable for work orders requiring `floor_slabs` as the deliverable, provided starting_stock includes `east_metric`, `west_metric`, and `source_sheets`.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory assumes a linear workflow; deviations (e.g., parallel processing of `calibrate_mosaic` or `extrude_walls`) may yield different outcomes.  
- **Missing Inputs:** If any intermediate output (e.g., `wall_solids` or `door_positions`) is absent, `build_floor_slabs` may fail, but this is not tested here.  

**Evidence:**  
Trajectory R12 (FP01) confirms success via incremental process_score increases and a publication_accepted terminal state. No irreversible failures occurred, validating the sequence.  

**Caveats:**  
A single successful instance does not confirm this sequence is universally optimal. Other workflows (e.g., calibrating fragments before stitching) may also work but are untested.
