---
name: dependency-fp04-r16
description: |
  Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**
---

### Provisional Skill: **Construct Floor Slabs and Cut Wall Openings for Complete Model**

**Supported Rules:**  
- When the required deliverable is a `complete_model` (rooms with floors and walls including door openings), **`build_floor_slabs`** and **`cut_openings`** are necessary steps.  
- **`build_floor_slabs`** must be executed if `floor_slabs` is not in the starting_stock (observed in trajectory R16, step 1).  
- **`cut_openings`** requires prior completion of **`resolve_door_positions`** (trajectory R16, steps 4 → 5).  

**Applicability:**  
- This sequence applies when `wall_solids` (from **`extrude_walls`**) and `door_positions` (from **`resolve_door_positions`**) are already available in the inventory.  
- The starting_stock in R16 included `wall_network` and `split_axes`, implying earlier steps (e.g., **`weld_endpoints`**, **`split_intersections`**) were already completed.  

**Unresolved Cases:**  
- **Untested possibility:** Could **`build_wall_footprints`** be skipped if `wall_footprints` already exist in starting_stock? (Not ruled out here; R16 executed it explicitly.)  
- **Evidence rules out:** Repeating **`build_floor_slabs`** after it is completed (trajectory R16 voids the candidate on repeat attempts).  

**Alternative Explanations:**  
- If `walls_with_openings` is already present in starting_stock, **`cut_openings`** might be skipped. However, R16’s success confirms the full sequence is valid.  

**Cited Trajectory:** R16 (steps 1–6).
