---
name: dependency-fp12-r18
description: |
  Skill: Wall Openings Require Door Position Resolution
---

### Skill: Wall Openings Require Door Position Resolution  
**Supported Rules**:  
1. **Sequence Dependency**: To produce `walls_with_openings`, the steps `resolve_door_positions` and `cut_openings` must follow `extrude_walls` (which depends on `build_wall_footprints`).  
   - **Applicability**: Confirmed by trajectory R18, where `resolve_door_positions` (step 3) and `cut_openings` (step 4) were critical to achieving the target output.  
   - **Observation**: The `walls_with_openings` output was only available after resolving door positions (step 3) and cutting openings (step 4).  

2. **Prerequisite Inputs**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are mandatory inputs for `cut_openings`.  
   - **Applicability**: Validated by the trajectory’s inventory progression, where `wall_solids` and `door_positions` were present before `cut_openings` was executed.  

**Unresolved Cases**:  
- **Alternative Path**: Could `cut_openings` be executed without `resolve_door_positions`?  
  - **Ruled Out**: The trajectory explicitly requires `resolve_door_positions` to generate `door_positions`, which is a prerequisite for `cut_openings` (as `cut_openings` depends on model coordinates for openings).  
- **Starting Stock Overlap**: Could `wall_network` or `wall_axes` (from starting stock) replace `build_wall_footprints`?  
  - **Untested**: The trajectory used `build_wall_footprints` but did not leverage existing `wall_network` or `wall_axes`. This could be an alternative, but the evidence does not confirm or refute it.  

**Caveats**:  
- This skill applies to cases where door positions are not precomputed (e.g., missing `door_positions` in starting stock).  
- The sequence assumes `wall_solids` are explicitly generated; if they are already present (e.g., from starting stock), `extrude_walls` may be skipped.  

**Cited Evidence**: Trajectory R18 (steps 1–4) confirms the sequence’s validity but does not test alternatives.

### Workflow
1. [reuse skill: resolve-door-positions | when: wall network is welded and room boundaries are traced | provides: door_positions]  
2. Execute `cut_openings` using `wall_solids` and `door_positions` from step 1 to produce `walls_with_openings`.

### Inputs / Expected Context
- `wall_solids` (from `extrude_walls`)  
- `door_positions` (from `resolve_door_positions`)  
- `split_axes` (from `split_intersections`)  
- `wall_network` (from `weld_endpoints`)  
- `room_boundaries` (from `trace_rooms`)  

### Verification
Confirm `door_positions` and `walls_with_openings` appear in `available_outputs` after execution.  

### Constraints / Guardrails
- Requires valid wall network geometry; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.  
- Must ensure `resolve_door_positions` completes successfully before `cut_openings`.
