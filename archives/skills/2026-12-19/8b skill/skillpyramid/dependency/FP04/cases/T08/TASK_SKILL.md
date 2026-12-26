# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor_slabs for every enclosed room by assembling the drawing, tracing room boundaries, and constructing slabs.

## Possible Strategies
1. Assemble fragmented drawings into a unified plan using `stitch_sheets`  
2. Trace enclosed rooms and their boundaries using `trace_rooms`  
3. Build floor slabs for each identified room using `build_floor_slabs`  

## Retrieved Lessons
- **resolve-door-positions-cut-openings-workflow**: Adapted for floor slab creation, emphasizing sequential dependency between plan assembly, room tracing, and slab construction.  

## Execution Checklist
- **Confirm assembled_plan**: Use `stitch_sheets` on source_sheets to create a unified drawing fragment.  
- **Trace room boundaries**: Execute `trace_rooms` to identify enclosed spaces from the assembled plan.  
- **Build floor slabs**: Apply `build_floor_slabs` to generate slabs for each traced room boundary.  
- **Verify completion**: Use `inspect` to confirm `floor_slabs` is in available_outputs and work units remain sufficient.  

## Cautions
- Cannot proceed without a unified plan (requires `stitch_sheets` first).  
- Limited work units (12 total) may restrict parallel operations; prioritize critical steps.  
- Ensure `trace_rooms` completes successfully before invoking `build_floor_slabs`.  
- Do not reuse `calibrate_mosaic` or door-related tools—this workflow focuses solely on floor slabs.  

Current observations and environment feedback always override this skill.