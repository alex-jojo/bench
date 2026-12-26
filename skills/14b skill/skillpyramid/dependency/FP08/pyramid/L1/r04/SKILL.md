---
name: dependency-fp08-r04
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Established Rules from Observations (Trajectory R04):**
- To produce `walls_with_openings`, **`cut_openings`** requires **`wall_solids`** (from **`extrude_walls`**) and **`door_positions`** (from **`resolve_door_positions`**).
- **`resolve_door_positions`** must be completed before **`cut_openings`** (observed in step 3, but **`extrude_walls`** was never executed).
- **`trace_rooms`** and **`build_floor_slabs`** are not strictly required for the target output `walls_with_openings` (they were executed but did not contribute to the final deliverable).

**Untested Possibilities:**
- Could **`extrude_walls`** be skipped if `wall_solids` already existed in `starting_stock`? (Not confirmed; `starting_stock` did not include `wall_solids`.)
- Might **`cut_openings`** succeed without **`resolve_door_positions`** if openings are predefined? (Ruled out by failure in step 4; `door_positions` was explicitly required.)

**Alternative Explanations Preserved:**
- The rejection of **`publish`** in step 4 might have been due to missing metadata or formatting, not just missing `walls_with_openings`. However, the trajectory explicitly states the target required `walls_with_openings`, which was unproduced.

**Actionable Dependency Chain:**
1. [reuse skill: wall-network-and-room-boundary-generation | when: wall axes and split axes available | provides: wall network and room boundaries]
2. **`resolve_door_positions`** → provides `door_positions`.
3. **`extrude_walls`** → generates `wall_solids` (prerequisite for **`cut_openings`**).
4. **`cut_openings`** (with `wall_solids` and `door_positions`) → produces `walls_with_openings`.
5. **`publish`** → only valid when `walls_with_openings` is confirmed. 

**Critical Omission in R04:**  
The trajectory failed because **`extrude_walls`** was never executed, leaving `wall_solids` unproduced. This blocks **`cut_openings`**, making publication invalid.
