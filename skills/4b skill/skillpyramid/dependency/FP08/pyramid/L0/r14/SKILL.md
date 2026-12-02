---
name: dependency-fp08-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of steps `trace_rooms`, `resolve_door_positions`, and `cut_openings` is required to generate `walls_with_openings` as the deliverable.  

**Observations:**  
- **Confirmed Rules:**  
  - `trace_rooms` (produces `room_boundaries`) must precede `resolve_door_positions` (produces `door_positions`), which in turn must precede `cut_openings` (produces `walls_with_openings`).  
  - The tool `cut_openings` is explicitly designed to act on `wall_solids` and `door_positions` to create `walls_with_openings`.  
  - The final `publish` action is valid only when `walls_with_openings` is in the confirmed inventory.  

- **Ruled-Out Possibility:**  
  - Skipping `resolve_door_positions` before `cut_openings` would fail, as the trajectory shows that `cut_openings` requires `door_positions` as an input.  

- **Untested Possibility:**  
  - Whether `cut_openings` could achieve the same result without `resolve_door_positions` (e.g., via alternative input sources). The trajectory does not explore this, so it remains unverified.  

**Alternative Explanations:**  
- `trace_rooms` might have been unnecessary if `wall_axes` or `wall_network` directly provided room boundaries, but the trajectory confirms `room_boundaries` is explicitly required for `resolve_door_positions`.  
- The order of `split_intersections` or `stitch_sheets` could affect `wall_solids`, but the trajectory does not test this, leaving it unresolved.  

**Applicability:**  
This skill applies to work orders requiring precise opening cuts in walls, where door positions must be resolved before modifying wall solids.
