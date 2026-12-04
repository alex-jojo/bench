---
name: dependency-fp11-r08
description: |
  Provisional Skill: **Extrude Walls and Cut Openings for Final Output**
---

### Provisional Skill: **Extrude Walls and Cut Openings for Final Output**

**Supported Rules:**  
- To produce `walls_with_openings`, the required steps are:  
  1. **`extrude_walls`** (to generate `wall_solids`)  
  2. **`resolve_door_positions`** (to locate openings in model coordinates, producing `door_positions`)  
  3. **`cut_openings`** (to cut openings in `wall_solids`, producing `walls_with_openings`).  

**Applicability:**  
- This sequence is inferred from the failure of `build_wall_footprints` (step 7 in trajectory R08), which voided the candidate. The tool `build_wall_footprints` produces `wall_footprints`, but this output is not part of the required path to `walls_with_openings`. The correct path instead relies on `extrude_walls` and `cut_openings`, which are untested in this trajectory but logically required based on the tool definitions.  

**Unresolved Cases:**  
- The exact order of `resolve_door_positions` and `cut_openings` (whether `resolve_door_positions` is strictly required before `cut_openings`) is untested here.  
- Alternative paths (e.g., using `wall_footprints` as input for `extrude_walls`) are not ruled out but also untested.  

**Observations from R08:**  
- The failure at step 7 (voided candidate) confirms that `build_wall_footprints` is not a valid step toward `walls_with_openings`.  
- The inventory at step 6 included `wall_network`, which is a prerequisite for `extrude_walls` (as `extrude_walls` likely requires wall geometry derived from `wall_network`).  

**Untested Possibility:**  
- Using `extrude_walls` on `wall_network` to generate `wall_solids`, followed by `cut_openings` to produce `walls_with_openings`, is the most plausible untested path.  

**Note:** A single trajectory cannot confirm or refute alternative sequences (e.g., whether `resolve_door_positions` is optional).

[reuse skill: generate-room-boundaries | when: wall_network available | provides: room_boundaries]
