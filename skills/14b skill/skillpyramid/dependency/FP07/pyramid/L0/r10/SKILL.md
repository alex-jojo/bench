---
name: dependency-fp07-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules:**  
- **Sequence of Processing:** To deliver `complete_model` (room floors + walls with door openings), the trajectory confirms the necessity of:  
  1. **`extrude_walls`** (generates `wall_solids` from `wall_network` in starting_stock).  
  2. **`trace_rooms`** (identifies `room_boundaries` for floor slab alignment).  
  3. **`build_floor_slabs`** (produces `floor_slabs` using `room_boundaries`).  
  4. **`resolve_door_positions`** (maps openings to model coordinates via `door_positions`).  
  5. **`cut_openings`** (applies `door_positions` to `wall_solids`, yielding `walls_with_openings`).  
  6. **`publish`** (requires all of `floor_slabs`, `walls_with_openings`, and `assembled_plan` from starting_stock).  

**Applicability:**  
- This sequence assumes `wall_network` and `assembled_plan` are pre-existing (from starting_stock). The steps are ordered to ensure dependencies (e.g., `wall_solids` must precede `cut_openings`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` be deferred until after `cut_openings`? The evidence does not rule this out, but reordering might risk misalignment of room boundaries with post-cut wall geometry.  
- **Evidence-Ruled-Out Case:** Repeating prior steps (e.g., re-running `extrude_walls`) is invalid, as confirmed by the "single-use" processing rule and the trajectory’s avoidance of voiding the candidate.  

**Citations:**  
- Trajectory **R10** (steps 1–6) demonstrates the successful application of this sequence. Observations confirm that all required outputs (`floor_slabs`, `walls_with_openings`) were present in `available_outputs` before `publish`.  

**Note:** This skill is provisional; alternative paths (e.g., using `split_axes` or `stitch_sheets` earlier) remain untested in this instance.
