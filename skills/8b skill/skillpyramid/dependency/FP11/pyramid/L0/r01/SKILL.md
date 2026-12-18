---
name: dependency-fp11-r01
description: |
  Provisional Skill: **Floor Slabs Require Room Boundaries**
---

### Provisional Skill: **Floor Slabs Require Room Boundaries**

**Supported Rules:**  
- **floor_slabs** can only be produced if **room_boundaries** are present in the inventory.  
- The sequence of operations to generate **room_boundaries** (e.g., `trace_rooms` after `weld_endpoints`, `split_intersections`, and `extract_wall_axes`) is necessary for completing the work order.  

**Observations from Trajectory R01:**  
1. **room_boundaries** were generated in step 6 via `trace_rooms`, and **floor_slabs** were built in step 7 using `build_floor_slabs`.  
2. The inventory before step 7 included **room_boundaries**, confirming it as a prerequisite for **floor_slabs**.  
3. Earlier steps (e.g., `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`) established the wall network and plan alignment required for room tracing.  

**Untested Possibilities:**  
- Could **floor_slabs** be generated without **room_boundaries** in other contexts? (Not ruled out here.)  
- Might alternative workflows (e.g., direct slab placement) bypass **room_boundaries**? (Evidence does not address this.)  

**Evidence Rules Out:**  
- **floor_slabs** cannot be produced without **room_boundaries** in this instance.  
- The workflow depends on sequential processing of wall data (axes → intersections → network → rooms) to enable slab creation.  

**Applicability:**  
This rule applies to work orders requiring **floor_slabs** as a deliverable, provided the starting inventory includes **east_metric** and **source_sheets** (as in R01).  

**Caveats:**  
A single trajectory cannot confirm universal rules. Other instances might involve different dependencies (e.g., direct slab extrusion without room tracing).
