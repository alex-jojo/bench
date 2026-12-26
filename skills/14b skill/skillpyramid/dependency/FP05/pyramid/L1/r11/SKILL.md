---
name: dependency-fp05-r11
description: |
  Provisional Skill: Door Position Workflow with Reused Wall Network
---

### Provisional Skill: Door Position Workflow with Reused Wall Network

**Supported Rule:**  
To deliver scheduled door positions in model coordinates (target `door_positions`), the following processing sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) from the assembled plan to define structural boundaries.  
2. [reuse skill: wall-network-construction | when: preparing wall network for door positioning | provides: wall_network]  
3. **Resolve door positions** (`resolve_door_positions`) using the finalized wall network.  

**Applicability:**  
This sequence was validated in trajectory **R11** where `assembled_plan` was already present in `starting_stock`. The steps were executed in order, producing `door_positions` and enabling successful publication.  

**Unresolved Cases:**  
- No evidence confirms whether alternative sequences (e.g., reordering `split_intersections` and `weld_endpoints`) would also work.  
- The rule does not exclude dependencies on untested tools like `trace_rooms` or `cut_openings` in this specific context.  

**Observations from R11:**  
- `extract_wall_axes` → `split_axes` → `wall_network` → `door_positions` was confirmed.  
- `assembled_plan` (from `starting_stock`) was sufficient to initiate the workflow.  

**Alternative Explanations:**  
- If `wall_network` could be derived via other means (e.g., `build_wall_footprints` + `extrude_walls`), this might bypass `split_intersections`/`weld_endpoints`. However, this remains untested.
