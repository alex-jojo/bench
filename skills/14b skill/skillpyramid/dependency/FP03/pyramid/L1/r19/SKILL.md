---
name: dependency-fp03-r19
description: |
  Provisional Skill: **Complete Model Assembly Requires Floor Slabs and Opened Walls**
---

### Provisional Skill: **Complete Model Assembly Requires Floor Slabs and Opened Walls**

**Observed Conditions (from trajectory R19):**  
- The `publish` action failed despite completing `wall_footprints`, indicating the deliverable `complete_model` requires additional components.  
- The `starting_stock` included `west_metric` and `source_sheets`, but `floor_slabs` and `walls_with_openings` were absent in the final inventory.  
- The trajectory omitted `build_floor_slabs` and `cut_openings` steps, which are required to produce the final deliverable.  

**Supported Rules:**  
1. **Necessary Outputs for Publication:**  
   - The `complete_model` target requires both `floor_slabs` (produced by `build_floor_slabs`) and `walls_with_openings` (produced by `cut_openings`).  
   - These outputs were not generated in trajectory R19, leading to the rejected publication.  

2. **Order Dependency:**  
   - `cut_openings` depends on `wall_solids` (produced by `extrude_walls`), which was not executed in the trajectory.  
   - `build_floor_slabs` likely depends on `room_boundaries` (from `trace_rooms`), which was also untested.  

**Untested Possibilities:**  
- Whether `resolve_door_positions` (to generate `door_positions`) is required before `cut_openings`.  
- Alternative paths to `walls_with_openings` (e.g., skipping `wall_footprints` or `extrude_walls`).  

**Evidence-Ruled-Out Cases:**  
- Publishing without `floor_slabs` and `walls_with_openings` is invalid (trajectory R19).  
- Reusing incomplete wall data (e.g., `wall_footprints` instead of `walls_with_openings`) does not satisfy the deliverable.  

**Alternative Explanations Preserved:**  
- The failure might also stem from missing calibration of the assembled plan (`calibrate_mosaic`), though this was untested.  
- The `trace_rooms` step (to generate `room_boundaries`) may be optional if `floor_slabs` can be derived differently.  

**Applicability:**  
This rule applies to work orders targeting `complete_model` in this instance. Further testing is needed to confirm if these outputs are universally required or context-dependent.

# Complete-Model-Assembly Workflow

## Purpose
Ensure model completeness by verifying both floor slabs and opened walls are present for publication.

## When to Use
When finalizing a model assembly workflow that requires both `floor_slabs` and `walls_with_openings` to be confirmed in the inventory before publishing.

## Inputs / Expected Context
- Starting_stock with `west_metric` and `source_sheets`
- Available_outputs including `wall_footprints`
- Reuse reference to `calibrate-stitch-process-axes-trace-build` for floor slab generation

## Workflow
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: uncalibrated fragments present | provides: floor_slabs and room_boundaries]
2. Extrude walls from footprints to generate `wall_solids` (extrude_walls)
3. Cut scheduled openings in wall solids to produce `walls_with_openings` (cut_openings)
4. Confirm both `floor_slabs` and `walls_with_openings` are in inventory

## Verification
Check inventory for presence of both `floor_slabs` and `walls_with_openings` before executing `publish`

## Constraints / Guardrails
- Requires `calibrate-stitch-process-axes-trace-build` to be available in the inventory
- Cannot be used if wall_solids are already pre-processed
- Must be executed after wall_footprints are confirmed

## Output
- Confirmed presence of both `floor_slabs` and `walls_with_openings` in inventory for model completeness
