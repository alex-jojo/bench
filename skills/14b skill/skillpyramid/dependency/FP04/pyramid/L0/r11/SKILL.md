---
name: dependency-fp04-r11
description: |
  Provisional Skill: Floor Slab Fabrication Workflow
---

### Provisional Skill: Floor Slab Fabrication Workflow

**Observed Conditions (Trajectory R11):**
- Starting inventory included `assembled_plan`, `split_axes`, `wall_axes`, and `metric_mosaic`.
- Required deliverable: `floor_slabs` for enclosed rooms.
- Successful sequence:  
  1. `weld_endpoints` → produced `wall_network` (joined wall endpoints).  
  2. `trace_rooms` → identified `room_boundaries`.  
  3. `build_floor_slabs` → generated required `floor_slabs`.  
  4. `publish` → submitted deliverable after all prerequisites were met.

**Supported Rules:**  
- To deliver `floor_slabs`, first ensure `wall_network` (via `weld_endpoints`) and `room_boundaries` (via `trace_rooms`) are present.  
- `build_floor_slabs` depends on `room_boundaries` and implicitly on prior wall network construction.  
- Submission requires all required outputs (`floor_slabs`) and their dependencies in confirmed inventory.

**Unresolved Cases:**  
- Untested whether `weld_endpoints` is strictly required if `wall_network` already exists in starting_stock.  
- Alternative paths (e.g., reordering `trace_rooms` and `weld_endpoints`) are not ruled out by this evidence.  

**Applicability:**  
This workflow applies when `floor_slabs` is the target and `room_boundaries`/`wall_network` are missing from starting_stock. Adjustments may be needed if starting_stock includes these outputs or if dependencies differ.
