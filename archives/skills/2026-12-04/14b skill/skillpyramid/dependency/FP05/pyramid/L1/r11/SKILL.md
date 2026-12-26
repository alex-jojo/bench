---
name: dependency-fp05-r11
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule**:  
When the target is to deliver `door_positions` and the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric`, the required processing sequence is:  
1. [reuse skill: wall-network-preparation | when: assembled_plan available | provides: wall_network]  
2. `resolve_door_positions` → produces `door_positions`  

**Applicability**:  
This sequence was confirmed in trajectory **R11** (observed steps 1–4). The `assembled_plan` in starting_stock bypasses the need for `stitch_sheets`, and the presence of `east_metric`/`west_metric` avoids recalibration steps.  

**Unresolved Cases**:  
- Untested: Could `split_intersections` be skipped if `wall_axes` are already non-intersecting?  
- Evidence rules out: No need to run `calibrate_mosaic` or `build_wall_footprints` when `assembled_plan` is already present.  

**Alternative Explanations**:  
Other paths (e.g., using `trace_rooms` first) are not invalidated but untested here. This skill assumes the observed sequence is optimal for this configuration.
