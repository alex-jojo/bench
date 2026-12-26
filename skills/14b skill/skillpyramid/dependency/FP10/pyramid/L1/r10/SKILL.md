---
name: dependency-fp10-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Wall Network Preparation
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Door Positioning First**: Resolve door positions (`resolve_door_positions`) before extruding walls to ensure openings align with model coordinates.  
   - *Observation*: Trajectory R10 executed `resolve_door_positions` (Step 1) before wall operations.  
2. **Room Boundaries Dependency**: Trace rooms (`trace_rooms`) to define room boundaries before building floor slabs.  
   - *Observation*: `trace_rooms` (Step 2) preceded `build_floor_slabs` (Step 3) in R10.  
3. **Wall Assembly Sequence**:  
   - Build wall footprints (`build_wall_footprints`) → Extrude walls (`extrude_walls`) → Cut openings (`cut_openings`).  
   - *Observation*: R10 followed this sequence (Steps 4–6) to produce `walls_with_openings`.  
4. **Submission Triggers**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.  
   - *Observation*: R10 submitted successfully after all required artifacts were present (Step 7).  

**Applicability**  
- Requires starting_stock with `assembled_plan` and `split_axes` (as in R10).  
- Uses `wall_network` and `door_positions` from the reused skill `wall-network-and-door-position-preparation`.  

**Unresolved Cases**  
- *Untested Possibility*: Could `weld_endpoints` or `split_intersections` be skipped if `wall_network` is already provided?  
- *Evidence Rules Out*: Repeating `extrude_walls` or `build_wall_footprints` (single-use operations).  

**Trajectory Evidence**  
- R10 successfully completed [reuse skill: wall-network-and-door-position-preparation | when: wall-network-and-door-position-preparation | provides: wall_network and door_positions] → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` → `publish`.  
- All steps earned reward 1, confirming their necessity for `complete_model`.  

**Alternative Explanations**  
- If `wall_solids` were precomputed, `extrude_walls` might be skipped. However, R10’s trajectory shows it was required.

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall-network-and-door-position-preparation | provides: wall_network and door_positions]
2. **Trace rooms** (`trace_rooms`) to define room boundaries.
3. **Build floor slabs** (`build_floor_slabs`) using room boundaries.
4. **Build wall footprints** (`build_wall_footprints`) from `assembled_plan`.
5. **Extrude walls** (`extrude_walls`) to create full-height wall solids.
6. **Cut openings** (`cut_openings`) using `door_positions` to finalize `walls_with_openings`.

## Verification
Confirm that `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present in the confirmed inventory after execution.

## Constraints / Guardrails
- Steps must be executed in sequence; reordering voids the candidate.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `split_axes` as prerequisites.
- `wall_network` and `door_positions` must be generated via `wall-network-and-door-position-preparation` before proceeding.
