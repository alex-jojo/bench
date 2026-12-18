---
name: dependency-fp06-r11
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence for Producing `walls_with_openings`**  
To generate `walls_with_openings`, the following steps must be executed in order:  
1. **Extrude walls** (`extrude_walls`) to produce `wall_solids`.  
2. **Resolve door positions** (`resolve_door_positions`) to determine opening locations.  
3. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` as inputs.  

**Observations Establish:**  
- The trajectory (R11) confirms that `walls_with_openings` is only achievable after `wall_solids` and `door_positions` are available.  
- The successful completion of `cut_openings` (step 6) depends on prior steps producing `wall_solids` (step 4) and `door_positions` (step 5).  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** Could `cut_openings` work without `door_positions`?  
  - **Evidence Rules Out:** The trajectory explicitly requires `door_positions` (step 5) before `cut_openings` (step 6), and omitting this step would void the candidate (per tool rules).  
- **Alternative Explanation:** Could `door_positions` be derived from other tools (e.g., `split_intersections`)?  
  - **Not Proven:** The trajectory uses `resolve_door_positions` directly, but no evidence confirms or denies other methods.  

**Applicability:**  
This sequence applies when the target is `walls_with_openings` and the starting inventory includes `wall_axes` (or derived outputs like `wall_network`).  

**Citation:**  
Trajectory R11 (steps 4–6) demonstrates the validated sequence.
