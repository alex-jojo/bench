---
name: dependency-fp07-r12
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To generate `door_positions` for a floor plan, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify enclosed spaces (`room_boundaries`).  
5. **Resolve door positions** (`resolve_door_positions`) using the processed wall network and room data.  

**Applicability:**  
This sequence was successful in trajectory **R12** (instance `FP07`), where `door_positions` were produced after these steps. The starting inventory included `assembled_plan`, `east_metric`, and `west_metric`, implying pre-calibrated fragments were sufficient for wall processing.  

**Unresolved Cases:**  
- **Untested possibility:** Could `split_intersections` or `weld_endpoints` be skipped if the input `assembled_plan` already contains resolved wall junctions?  
- **Evidence rules out:** Reusing unprocessed `wall_axes` (without splitting/welding) directly for `resolve_door_positions`—this would fail due to missing `wall_network` and `room_boundaries` dependencies.  

**Alternative Explanations:**  
The order of `trace_rooms` and `resolve_door_positions` might be flexible if room boundaries are not strictly required for door positioning. However, this trajectory confirms the current sequence as valid.  

**Cited Trajectory:** R12 (successful `door_positions` generation).
