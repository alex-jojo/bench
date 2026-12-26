---
name: dependency-fp03-r03
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Observed Dependencies (from trajectory R03):**
- **Calibration prerequisites**: `calibrate_east_sheet` and `calibrate_west_sheet` must complete before `stitch_sheets` to assemble a unified plan (`assembled_plan`).  
- **Wall network pipeline**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries] generates `wall_network` and `room_boundaries`, which are required for accurate door positioning.  
- **Door resolution dependency**: `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` to compute `door_positions`.  

**Evidence-Based Rules:**  
- ✅ `door_positions` can only be generated after `assembled_plan`, `wall_network`, and `room_boundaries` are confirmed in inventory.  
- ❌ Repeating prior operations (e.g., re-running `calibrate_east_sheet`) voids the candidate, as seen in the irreversible failure rule.  

**Unresolved Alternatives:**  
- The trajectory assumes `stitch_sheets` requires both `east_metric` and `west_metric` (from starting_stock). It is unclear if partial calibration (e.g., only `west_metric`) could suffice.  
- The order of wall processing steps (`split_intersections` vs. `weld_endpoints`) may be reorderable if dependencies are met, but this was not tested.  

**Submission Triggers:**  
- `publish` is valid only when `door_positions` is in inventory, alongside all intermediate artifacts.  

**Caveat:**  
A single trajectory cannot confirm universal rules (e.g., "always calibrate both fragments first"). Alternative paths (e.g., skipping `trace_rooms`) remain untested.
