---
name: dependency-fp01-r02
description: |
  Provisional Skill: **Room Floor Slab Workflow** (delegates plan preparation)
---

### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules**  
- **To deliver floor slabs for enclosed rooms**, the following sequence is required:  
  1. [reuse skill: plan-preparation-workflow | when: plan calibration needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
  2. Use room boundaries from plan preparation to build floor slabs (`build_floor_slabs`).  
  3. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

**Applicability**  
- This workflow applies when the target is **room floor slabs** and the starting stock includes `west_metric` but lacks `east_metric`.  
- The sequence assumes **no prior wall solids or openings** are required (e.g., `cut_openings` or `extrude_walls` are not used here).  

**Unresolved Cases**  
- **Untested possibilities**:  
  - Could `calibrate_west_sheet` have been omitted if `west_metric` was already sufficient?  
- **Ruled out by evidence**:  
  - Steps involving `door_positions`, `walls_with_openings`, or `metric_mosaic` are unnecessary for this task.  
  - Reusing `wall_footprints` or `room_boundaries` from prior processing is not required here.  

**Trajectory Evidence**  
- **R02** confirms that `floor_slabs` depends on `room_boundaries`, which requires a complete wall network (`wall_network`).  
- `stitch_sheets` and `calibrate_east_sheet` are mandatory to assemble the plan before tracing rooms.  

**Alternative Explanations**  
- If `assembled_plan` were pre-supplied, `calibrate_east_sheet` and `stitch_sheets` might be skipped.  
- A different starting stock (e.g., missing `west_metric`) would require recalibrating both fragments.

--- SKILL 2 ---
name: plan-preparation-workflow
description: Prepare foundational plan data for room and wall modeling

# Plan Preparation Workflow

## Purpose
Generate essential plan data (assembled_plan, split_axes, wall_network, room_boundaries) by calibrating fragments, assembling plans, processing axes, and defining room boundaries

## When to Use
When foundational plan data is required before executing task-specific operations like door positioning, floor slabs, or wall openings

## Inputs / Expected Context
- Starting stock with at least one calibrated fragment (east_metric/west_metric)
- Unassembled drawing fragments (source_sheets)
- No prior wall network or room boundaries

## Workflow
1. Stitch drawing fragments into a common frame using `stitch_sheets` → produces `assembled_plan`
2. Calibrate east and west fragments: 
   - [reuse skill: calibrate-east-sheet | when: east fragment needs calibration | provides: east_metric]
   - [reuse skill: calibrate-west-sheet | when: west fragment needs calibration | provides: west_metric]
3. Extract wall axes across the plan using `extract_wall_axes` → produces `wall_axes`
4. Split axes at crossings and junctions using `split_intersections` → produces `split_axes`
5. Join coincident endpoints into a wall network using `weld_endpoints` → produces `wall_network`
6. Identify enclosed rooms and their boundaries using `trace_rooms` → produces `room_boundaries`

## Verification
Confirm presence of:
- `assembled_plan` (from stitch_sheets)
- `split_axes` (from split_intersections)
- `wall_network` (from weld_endpoints)
- `room_boundaries` (from trace_rooms)

## Constraints / Guardrails
- Requires at least one calibrated fragment (east_metric or west_metric) in starting_stock
- Must execute in sequential order: stitching → calibration → axis extraction → splitting → welding → room tracing
- Fails if any calibration step produces invalid metrics
- Cannot be reused if all required outputs already exist in inventory

## Output
Foundational plan data artifacts:
- Assembled plan (`assembled_plan`)
- Processed wall axes (`split_axes`)
- Connected wall network (`wall_network`)
- Enclosed room boundaries (`room_boundaries`)
