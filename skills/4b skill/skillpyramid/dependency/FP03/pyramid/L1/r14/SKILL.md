---
name: dependency-fp03-r14
description: |
  **Provisional Skill:**
---

The trajectory establishes that the required deliverable (`complete_model`) is achieved by sequentially executing the following operations:  
1. **build_wall_footprints** → produces `wall_footprints`.  
2. **extrude_walls** → produces `wall_solids`.  
3. **trace_rooms** → produces `room_boundaries`.  
4. **build_floor_slabs** → produces `floor_slabs`.  
5. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]  
6. **cut_openings** → produces `walls_with_openings`.  
7. **publish** → finalizes the deliverable using all required outputs.  

**Observations Establish:**  
- All steps were completed without irreversible failure (`operation.status` = "processing_completed").  
- The final `publish` action was accepted (`task_success` = true), confirming the presence of all required artifacts (`complete_model`).  
- The starting stock (`assembled_plan`, `east_metric`, `west_metric`, etc.) was reused, avoiding redundant processing.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested possibility:** Alternative calibration (e.g., `calibrate_mosaic`) could have been used instead of `stitch_sheets` to assemble the plan. However, the trajectory relied on `assembled_plan` from the starting stock, making this path unnecessary.  
- **Ruled-Out case:** Repeating completed operations (e.g., `extrude_walls` after `wall_solids` was already produced) would void the candidate, but the trajectory avoided this by strictly following missing dependencies.  

**Alternative Explanations:**  
- The success of `publish` could hypothetically depend on `split_axes` or `wall_network` being used in a different way, but the trajectory’s steps directly align with the required outputs.  
- The final `publish` might have been accepted despite incomplete calibration (e.g., `calibrate_east_sheet`/`west_sheet`), but the starting stock already included `east_metric` and `west_metric`, making calibration redundant.  

**Applicability:**  
This skill is valid for work orders requiring room floors, walls, and door openings, provided starting stock includes `assembled_plan` and metric data (`east_metric`, `west_metric`).  

# Resolve Door Positions

## Purpose  
Locate door openings within wall structures using predefined axes and intersection data.

## When to Use  
When wall axes and split intersection axes are available to define door placement in model coordinates.

## Inputs / Expected Context  
- wall_axes: Extracted wall axes from the plan  
- split_axes: Split intersection axes for precise alignment  
- wall_solids: Wall structures for opening placement  

## Workflow  
1. Verify wall_axes and split_axes are available in the inventory  
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]  
3. Generate door_positions output for subsequent processing  

## Verification  
Check that door_positions is produced and confirmed in the inventory after execution.  

## Constraints / Guardrails  
- Requires wall_axes and split_axes to be available  
- Single-use tool; cannot be repeated with missing inputs  
- Cannot be used without valid wall_solids context  

## Output  
door_positions: Scheduled door openings aligned with wall structures in model coordinates
