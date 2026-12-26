---
name: dependency-fp11-r12
description: |
  Provisional Skill: Door Position Workflow
---

### Provisional Skill: Door Position Workflow

**Supported Rule:**  
When the target deliverable is *door_positions* and the starting inventory includes `assembled_plan`, `east_metric`, and `west_metric`, the required processing sequence is:  
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` → `publish`.  

**Applicability:**  
- This sequence was confirmed in trajectory **R12** (observed in steps 1–6).  
- The `assembled_plan` and metric data (`east_metric`, `west_metric`) were pre-existing, so wall-axis extraction and room boundary identification were prerequisites for resolving door positions.  
- `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`), which were explicitly generated in the trajectory.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., skipping `split_intersections` or reordering `trace_rooms`/`weld_endpoints`).  
- The necessity of `extract_wall_axes` and `split_intersections` is inferred from the dependency chain but not tested in isolation.  

**Observations from R12:**  
- All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) were required to trigger `resolve_door_positions`.  
- Submission via `publish` was only valid after `door_positions` was confirmed in the inventory (step 5).  

**Alternative Explanations Preserved:**  
- The dependency graph might vary if `assembled_plan` or metric data were missing or incomplete.  
- Other tools (e.g., `build_wall_footprints`, `cut_openings`) were not tested in this context.
