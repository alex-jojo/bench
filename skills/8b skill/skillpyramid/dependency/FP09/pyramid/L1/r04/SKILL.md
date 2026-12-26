---
name: dependency-fp09-r04
description: |
  Construct wall openings by first calibrating the wall network and then extruding walls to create solids for cutting.
---

### Provisional Skill: Wall Openings Require Extrusion and Cutting with Network Calibration  
**Supported Rules**:  
1. **Network Calibration Precedes Openings**: To produce `walls_with_openings`, the wall network must first be constructed via `split_intersections` and `weld_endpoints` using the `wall-network-calibration-and-construction` skill.  
2. **Extrusion Depends on Footprints**: The `extrude_walls` tool requires `wall_footprints` (produced by `build_wall_footprints`) to generate `wall_solids`.  
3. **Cutting Depends on Door Positions**: The `cut_openings` tool requires `door_positions` (already in starting_stock) and `wall_solids` to execute.  
4. **Missing Steps Cause Rejection**: The trajectory failed to execute `extrude_walls` or `cut_openings`, leaving `walls_with_openings` unproduced, leading to publication rejection.  

**Observations**:  
- The trajectory included `build_wall_footprints` (producing `wall_footprints`) but skipped `extrude_walls`, which is critical for generating `wall_solids`.  
- `door_positions` was present in starting_stock, but without `wall_solids`, `cut_openings` could not proceed.  
- The final `publish` action failed because `walls_with_openings` was missing from the inventory.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` or `split_axes` bypass the need for `extrude_walls`? The evidence rules this out, as `wall_solids` is explicitly required for `cut_openings`.  
- **Redundant Steps**: The `trace_rooms` and `build_floor_slabs` steps, while valid, were irrelevant to the required output and did not contribute to the task success.  

**Applicability**: This skill applies to workflows requiring `walls_with_openings` as a deliverable, where `extrude_walls` and `cut_openings` must be executed in sequence after `build_wall_footprints` and network calibration.  

**Trajectory ID**: R04 (FP09)  
**Outcome**: Task failure due to missing critical steps, not due to invalid actions.

## Purpose
Construct wall openings by first calibrating the wall network and then extruding walls to create solids for cutting.

## When to Use
After calibrating fragments and assembling the plan, when wall openings need to be created for subsequent operations.

## Inputs / Expected Context
- `wall_footprints` from `build_wall_footprints`
- `door_positions` from starting_stock
- `east_metric` and `west_metric` for calibration (implicitly via reused skill)

## Workflow
1. [reuse skill: wall-network-calibration-and-construction | when: wall footprints exist | provides: wall network]
2. Execute `extrude_walls` to generate `wall_solids` from `wall_footprints`.
3. Use `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`.

## Verification
Confirm presence of `wall_network`, `wall_solids`, and `walls_with_openings` in inventory after execution.

## Constraints / Guardrails
- Requires `build_wall_footprints` and `door_positions` as prerequisites
- Cannot be applied to non-calibrated or non-assembled plans
- Must precede operations dependent on `walls_with_openings`

## Output
`walls_with_openings` for subsequent room tracing and floor slab construction
