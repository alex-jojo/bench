---
name: dependency-fp12-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The work order completes the floor-plan model by sequentially applying key operations, including a reuse of the `resolve-door-positions` tool to generate `door_positions`.

**Observations Establish:**  
- All required operations (e.g., `trace_rooms`, `build_floor_slabs`) were completed without failure, with intermediate outputs (e.g., `room_boundaries`, `wall_solids`, `walls_with_openings`) confirmed in the inventory.  
- The final `publish` action was accepted (`task_success`: true), indicating all artifacts for `complete_model` were validated.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could alternative sequences (e.g., calibrating fragments first via `calibrate_east_sheet`/`calibrate_west_sheet`) achieve the same result?  
- **Ruled Out:** The starting stock already includes `assembled_plan` and `metric_mosaic`, making calibration redundant for the final deliverable.  

**Alternative Explanations:**  
- The success could depend on the specific order of steps (e.g., `trace_rooms` first to define room boundaries before building slabs).  
- The `split_axes` and `wall_network` in starting stock may have simplified wall alignment, but this is not explicitly confirmed by the trajectory.  

**Trajectory Cited:** R12 (steps 1–7).

# Dependency-FP12-R12

## Purpose
Construct the floor-plan model by reusing critical operations for door positioning and wall alignment.

## When to Use
When building a floor-plan model requiring door placement, wall alignment, and room boundary definition.

## Inputs / Expected Context
- `room_boundaries` from `trace_rooms`  
- `wall_solids` from `extrude_walls`  
- `wall_network` from `weld_endpoints`  
- `split_axes` from `split_intersections`  
- `wall_axes` from `extract_wall_axes`  
- `metric_mosaic` from `calibrate_mosaic`

## Workflow
1. **Trace rooms** (`trace_rooms`) → `room_boundaries`  
2. **Build floor slabs** (`build_floor_slabs`)  
3. **Build wall footprints** (`build_wall_footprints`)  
4. **Extrude walls** (`extrude_walls`) → `wall_solids`  
5. [reuse skill: resolve-door-positions | when: wall axes, room boundaries, and wall networks are available | provides: door_positions]  
6. **Cut openings** (`cut_openings`) → `walls_with_openings`  
7. **Publish** (`publish`) → task accepted.

## Verification
Confirm `door_positions` are in the confirmed inventory before publication.

## Constraints / Guardrails
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) are unnecessary due to pre-existing `assembled_plan`.  
- Reuse of `resolve-door-positions` requires valid inputs from `wall_axes`, `room_boundaries`, and `wall_network`.

## Output
Complete floor-plan model with door positions, wall alignments, and room boundaries.
