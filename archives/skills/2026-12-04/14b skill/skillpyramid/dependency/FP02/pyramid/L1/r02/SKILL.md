---
name: dependency-fp02-r02
description: |
  Provisional Skill: **Room Boundaries Enable Floor Slab Construction with Wall Openings**
---

### Provisional Skill: **Room Boundaries Enable Floor Slab Construction with Wall Openings**

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the `trace_rooms` operation must first generate `room_boundaries` (observed in step 7 of trajectory R02). This output is required to trigger `build_floor_slabs` (which produces the target `floor_slabs`). The failure to submit in R02 occurred because `floor_slabs` were never generated, despite completing `trace_rooms`. The revised workflow now ensures wall-opening fabrication is completed before slab construction.

**Applicability:**  
- **Required Precondition:** `room_boundaries` must be in the inventory before invoking `build_floor_slabs`.  
- **Observed Dependency:** In R02, `trace_rooms` was executed (producing `room_boundaries`), but `build_floor_slabs` was omitted. This explains the missing `floor_slabs` and the rejected submission.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `build_floor_slabs` requires additional inputs beyond `room_boundaries` (e.g., `walls_with_openings`).  
- Alternative paths (e.g., reusing `wall_footprints` instead of `room_boundaries`) are not tested here.  

**Evidence:**  
- Trajectory R02 shows `trace_rooms` succeeded (step 7) but `build_floor_slabs` was never called.  
- The submission failed because `floor_slabs` were absent from the inventory.  

**Actionable Insight:**  
In future tasks, after confirming `room_boundaries` via `trace_rooms`, invoke the `extrude-walls-cut-openings-sequence` to ensure `walls_with_openings` are available, then call `build_floor_slabs` to satisfy the deliverable.

## Workflow
1. Execute `trace_rooms` to generate `room_boundaries` (required input for floor slab construction).
2. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]
3. Invoke `build_floor_slabs` using `room_boundaries` and `walls_with_openings` as inputs.

## Inputs / Expected Context
- `wall_network` (from prior wall assembly operations)
- `door_positions` (from door scheduling operations)
- `room_boundaries` (from `trace_rooms`)

## Verification
Confirm both `room_boundaries` and `walls_with_openings` are in the inventory before executing `build_floor_slabs`. Verify `floor_slabs` is generated and submitted.

## Constraints / Guardrails
- Must execute `trace_rooms` before `extrude-walls-cut-openings-sequence`
- Requires `wall_network` and `door_positions` to be available for the wall-opening sequence
- Cannot reuse prior `walls_with_openings` (single-use constraint)
- Requires sufficient work units to complete all operations

## Output
`floor_slabs` (room floor slabs, dependent on completed wall-opening sequence)
