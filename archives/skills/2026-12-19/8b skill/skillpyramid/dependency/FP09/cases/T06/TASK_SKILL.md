# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by assembling fragmented drawings, constructing wall networks, and resolving scheduled openings in model coordinates.

## Possible Strategies
1. **Assemble Fragments**: Use `stitch_sheets` to combine east/west fragments into `assembled_plan` (starting_stock includes `source_sheets`, `east_metric`, `west_metric`).  
2. **Calibrate Assembled Plan**: Use `calibrate_mosaic` to align fragments into metric coordinates.  
3. **Extract Wall Axes**: Use `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  
4. **Refine Wall Network**: Split axes with `split_intersections` and weld endpoints with `weld_endpoints` to create `wall_network` (required by `resolve_door_positions`).  
5. **Extrude Walls**: Generate full-height walls with `extrude_walls` to produce `wall_solids`.  
6. **Cut Openings**: Use `cut_openings` on `wall_solids` to create `walls_with_openings` (prerequisite for door position resolution).  
7. **Resolve Positions**: Call `resolve_door_positions` to locate openings in model coordinates.  
8. **Finalize**: Use `publish` once `door_positions` is confirmed in inventory.

## Retrieved Lessons
- **Wall Network Dependency** (`dependency-fp09-r12`): `resolve_door_positions` requires `wall_network` via `extract_wall_axes → split_intersections → weld_endpoints`.  
- **Openings Prerequisite** (`dependency-fp09-r07`): `resolve_door_positions` needs `walls_with_openings` (from `cut_openings` after `extrude_walls`).  
- **Critical Deliverable** (`dependency-fp09-r15`): Missing `door_positions` invalidates publication; ensure `resolve_door_positions` is called before `publish`.

## Execution Checklist
1. **Confirm Inputs**:  
   - `source_sheets`, `east_metric`, `west_metric` must be in starting_stock.  
   - `assembled_plan` must be generated via `stitch_sheets`.  
2. **Calibrate Assembled Plan**:  
   - Call `calibrate_mosaic` to align fragments.  
3. **Build Wall Network**:  
   - Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.  
4. **Generate Wall Solids**:  
   - Use `extrude_walls` to create `wall_solids`.  
5. **Cut Openings**:  
   - Call `cut_openings` on `wall_solids` to produce `walls_with_openings`.  
6. **Resolve Door Positions**:  
   - Trigger `resolve_door_positions` to generate `door_positions`.  
7. **Publish**:  
   - Use `publish` only when `door_positions` is confirmed in inventory and `remaining_calls` > 0.

## Cautions
- **Sequential Dependency**: Missing steps (e.g., skipping `wall_network`) voids the workflow.  
- **Single-Use Tools**: Repeating operations like `extrude_walls` or `cut_openings` fails the task.  
- **Resource Limits**: Monitor `work_units` (12 available) to avoid exceeding limits.  
- **Validation**: Use `inspect` to confirm `door_positions` is in `available_outputs` before publishing.  

Current observations and environment feedback always override this skill.