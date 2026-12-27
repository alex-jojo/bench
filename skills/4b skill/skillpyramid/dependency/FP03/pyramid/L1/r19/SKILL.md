---
name: dependency-fp03-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the steps `calibrate_east_sheet`, `stitch_sheets`, `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `build_wall_footprints` were successfully completed, producing outputs like `assembled_plan`, `wall_axes`, `split_axes`, and `wall_footprints`. However, the final publication was rejected, indicating the required output `complete_model` was not met.  

**Observations Establish:**  
- The `resolve_door_positions` step was omitted, leaving scheduled door openings unresolved.  
- The `metric_mosaic` (required for calibration) was not generated, though `east_metric` and `west_metric` were available.  
- The `door_positions` output, critical for aligning openings with walls, was not produced.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled Out:** The required output `complete_model` was not achieved because the missing `door_positions` and uncalibrated `metric_mosaic` (via `calibrate_mosaic`) prevent final validation.  
- **Untested:** The rejection might stem from an unaddressed error in `wall_network` construction or misalignment between `assembled_plan` and `wall_footprints`, though these are not explicitly flagged in the observations.  

**Alternative Explanations Preserved:**  
- The publication rejection could result from incomplete calibration (`metric_mosaic` not generated) rather than missing door positions.  
- The `resolve_door_positions` step might have been redundant if `walls_with_openings` (from `cut_openings`) was already in the inventory, though this step was not executed.  

**Key Rule:**  
The `publish` tool requires all artifacts for `complete_model` (including `door_positions` and `metric_mosaic`) to be confirmed in the inventory. The absence of these outputs, despite partial progress, invalidates the final submission.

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
4. Proceed with build_wall_footprints and other required steps

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
