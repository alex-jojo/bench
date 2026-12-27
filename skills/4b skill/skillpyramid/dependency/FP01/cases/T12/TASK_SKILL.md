# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a structured workflow to generate a complete floor-plan model with all scheduled door openings, leveraging starting_stock outputs and required processing steps.

## Possible Strategies
1. Confirm availability of starting_stock outputs (assembled_plan, door_positions, etc.)  
2. Execute missing processing steps to generate floor_slabs, wall_solids, and other required outputs  
3. Integrate all elements into a complete_model through stitching, calibration, and wall modification  

## Retrieved Lessons
- **Critical Step:** `build_floor_slabs` must be explicitly called to generate `floor_slabs` (no alternative tool produces this output).  
- **Integration Requirement:** `door_positions` must be aligned with `wall_solids` via `cut_openings`.  
- **Calibration:** `assembled_plan` requires calibration via `calibrate_mosaic`.  
- **Workflow Order:** `trace_rooms` → `weld_endpoints` → `build_floor_slabs` for consistent wall network and floor slab generation.  

## Execution Checklist
1. **Confirm starting_stock availability:**  
   - `assembled_plan`, `door_positions`, `east_metric`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, `west_metric`  

2. **Execute missing processing steps:**  
   - **`stitch_sheets`** (if not already in inventory) to align fragments  
   - **`calibrate_mosaic`** to finalize assembled_plan calibration  
   - **`trace_rooms`** to derive room_boundaries (if not already present)  
   - **`weld_endpoints`** to create wall_network (if not already present)  
   - **`build_floor_slabs`** to generate floor_slabs (critical missing output)  
   - **`resolve_door_positions`** to map openings in model coordinates  
   - **`cut_openings`** to modify wall_solids with door positions  

3. **Verify final integration:**  
   - Confirm `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory  
   - Ensure `assembled_plan` is calibrated and `wall_network` is complete  

4. **Submit final model:**  
   - Use `publish` only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are confirmed  

## Cautions
- **Do not repeat operations:** `build_floor_slabs` must be called once (no re-execution allowed).  
- **Order dependencies:** `trace_rooms` and `weld_endpoints` must precede `build_floor_slabs`.  
- **Calibration requirement:** `calibrate_mosaic` must be applied to `assembled_plan` before publication.  
- **Resource constraints:** Ensure `work_units` and `remaining_calls` are sufficient for all steps.  
- **Failure mode:** Missing `floor_slabs` will permanently void the candidate and require re-execution of `build_floor_slabs`.  

Current observations and environment feedback always override this skill.