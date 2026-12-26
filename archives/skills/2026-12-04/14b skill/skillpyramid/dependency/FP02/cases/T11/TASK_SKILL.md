# Floor Slab Generation for Enclosed Rooms  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for every enclosed room based on an assembled plan (`assembled_plan`) and room boundary tracing.  

## Possible Strategies  
1. Confirm `assembled_plan` is available in starting_stock.  
2. Use `trace_rooms` to derive `room_boundaries` from the plan.  
3. Apply `build_floor_slabs` to produce slabs using `room_boundaries`.  
4. Submit via `publish` once `floor_slabs` is confirmed in inventory.  

## Retrieved Lessons  
- **dependency-fp02-r02**: Room boundaries (`room_boundaries`) must be generated via `trace_rooms` before invoking `build_floor_slabs`. Failure to call `build_floor_slabs` after tracing rooms results in missing output.  
- **dependency-fp02-r15**: `build_floor_slabs` requires `room_boundaries` and optionally `walls_with_openings` if wall geometry is needed for alignment.  
- **dependency-fp02-r20**: Ensure `assembled_plan` is validated and no prior processing (e.g., `extrude_walls`) has consumed work units unnecessarily.  

## Execution Checklist  
1. **Inspect** available_outputs to confirm `assembled_plan` is in starting_stock.  
2. Execute `trace_rooms` to generate `room_boundaries` (required input for `build_floor_slabs`).  
3. Execute `build_floor_slabs` using `room_boundaries` as input.  
4. **Inspect** inventory to confirm `floor_slabs` is present.  
5. Use `publish` to submit the deliverable once all requirements are met.  

## Cautions  
- Do not reuse prior wall-processing steps (e.g., `extrude_walls`) unless `walls_with_openings` are explicitly required for slab alignment.  
- Ensure `assembled_plan` is fully registered before tracing rooms.  
- Avoid redundant processing (e.g., re-running `trace_rooms`) as it consumes work units and voids the candidate.  
- Submit only after `floor_slabs` is confirmed in inventory; premature submission fails.  

Current observations and environment feedback always override this skill.