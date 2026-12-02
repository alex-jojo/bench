---
name: dependency-fp04-r15
description: |
  Skill: **Build Floor Slabs Post-Room Tracing**
---

### Skill: **Build Floor Slabs Post-Room Tracing**  
**Supported Rules:**  
- **Necessity of `build_floor_slabs`:** The trajectory demonstrates that `floor_slabs` (the required output) is absent when `publish` is attempted. Since `trace_rooms` (step 2) produces `room_boundaries` but no floor slab data, the missing step is explicitly invoking `build_floor_slabs` after room boundaries are defined. This aligns with the tool’s purpose to "Build the room floor slabs" and is critical for fulfilling the work order’s target.  

**Applicability:**  
- **Required when:** `trace_rooms` is used to define room boundaries but `floor_slabs` is not yet generated.  
- **Precedence:** Must occur after `extrude_walls` (to ensure wall solids exist) and `trace_rooms` (to align floor slabs with room boundaries).  

**Unresolved Cases:**  
- **Alternative dependency paths:** Could `floor_slabs` be derived from other outputs (e.g., `wall_solids` or `metric_mosaic`)? The evidence rules this out, as `floor_slabs` is only produced by `build_floor_slabs`, and the trajectory’s failure confirms its absence.  
- **Tool ordering ambiguity:** Could `build_floor_slabs` be interleaved with `resolve_door_positions`? The trajectory’s rejection suggests that `floor_slabs` must be present for `publish` to succeed, regardless of door positioning.  

**Citation:**  
- **Trajectory R15 (FP04):** Step 4’s `publish` rejection confirms `floor_slabs` was missing. Step 2’s `trace_rooms` output (`room_boundaries`) indicates the prerequisite for floor slab construction was met but not acted upon.  

**Note:** This skill does not establish an "always" rule but identifies a critical missing step in the workflow for this instance.
