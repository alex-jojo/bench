---
name: dependency-fp05-r12
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow

**Established Rules (from trajectory R12):**  
- **[reuse skill: wall-network-construction | when: wall axes available | provides: connected wall network]** is required before **`build_wall_footprints` → `wall_footprints`**.  
- **`wall_network`** (from reuse) and **`wall_axes`** (from starting_stock) are prerequisites for **`build_wall_footprints` → `wall_footprints`**.  
- **`trace_rooms` → `room_boundaries`** depends on **`wall_footprints`** and **`assembled_plan`** (from starting_stock).  
- **`build_floor_slabs` → `floor_slabs`** requires **`room_boundaries`** and **`wall_footprints`** as inputs.  

**Untested Possibilities:**  
- Whether **`split_intersections`** could be omitted if **`wall_axes`** (from starting_stock) already contains split data.  
- If **`weld_endpoints`** could be replaced by **`stitch_sheets`** (if `assembled_plan` implies endpoint alignment).  

**Ruled Out in This Case:**  
- **`calibrate_east_sheet`**/**`calibrate_west_sheet`** (already in starting_stock) are unnecessary for floor slab delivery.  
- **`extrude_walls`**/**`cut_openings`** are irrelevant to this task’s target of room floors.  

**Alternative Explanations Preserved:**  
- The dependency graph assumes **`assembled_plan`** implicitly includes room geometry; this may not hold in cases where **`stitch_sheets`** is required.  
- **`trace_rooms`** might alternatively depend on **`wall_network`** instead of **`wall_footprints`** in other configurations.  

**Submission Triggers:**  
- Only after **`floor_slabs`** is confirmed in available_outputs, alongside **`assembled_plan`** and **`room_boundaries`** (from starting_stock).
