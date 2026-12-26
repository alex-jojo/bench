---
name: dependency-fp06-r04
description: |
  Provisional Skill: **Wall Opening Preparation Workflow** (with wall network reuse)
---

### Provisional Skill: **Wall Opening Preparation Workflow**

**Supported Rule**:  
To deliver `walls_with_openings`, the sequence **[reuse skill: wall-axis-network-construction | when: wall geometry assembly | provides: connected wall network] → extrude_walls → cut_openings** is required. This is inferred from the failure to submit in trajectory R04, where `walls_with_openings` was absent despite completing `resolve_door_positions` (producing `door_positions`) and `trace_rooms` (producing `room_boundaries`). These steps did not contribute to the required output, confirming they are not part of the critical path for `walls_with_openings`.

**Applicability**:  
- **Required Operations**:  
  - `[reuse skill: wall-axis-network-construction | when: wall geometry assembly | provides: connected wall network]` must precede `extrude_walls` (produces `wall_solids`)  
  - `extrude_walls` must precede `cut_openings` (produces `walls_with_openings`).  
  - `resolve_door_positions` is unnecessary for this deliverable (observed in R04, where it earned a reward but did not enable submission).  

- **Untested Possibility**:  
  The trajectory does not confirm whether `extrude_walls` alone (without `cut_openings`) would produce a valid intermediate state.  

- **Evidence-Ruled-Out Cases**:  
  - Building floor slabs (`build_floor_slabs`) or tracing rooms (`trace_rooms`) are not required for `walls_with_openings` (observed in R04, where these steps did not enable submission).  

**Unresolved Cases**:  
- Whether `wall_footprints` is a prerequisite for `extrude_walls` remains untested.  
- The role of `split_axes` or `wall_axes` in enabling `extrude_walls` is not clarified by this trajectory.  

**Cited Trajectory**: R04 (outcome: `task_success`: false, missing `walls_with_openings`).

--- SKILL 2 ---
name: wall-axis-network-construction
description: Construct a connected wall axis network from plan geometry

# Wall Axis Network Construction

## Purpose
Generate a topologically connected wall network by processing wall axes and resolving intersections

## When to Use
When preparing wall geometry for extrusion, door positioning, or room boundary identification

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)

## Workflow
1. Extract wall axes across the plan using `extract_wall_axes`
2. Split axes at crossings and junctions using `split_intersections`
3. Join coincident endpoints into a wall network using `weld_endpoints`

## Verification
Confirm `wall_network` is present in inventory after execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- `metric_mosaic` must be available in inventory for axis calibration

## Output
`wall_network` (connected wall axis system)
