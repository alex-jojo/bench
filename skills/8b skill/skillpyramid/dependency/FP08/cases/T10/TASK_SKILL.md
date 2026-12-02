# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from source drawings through sequential processing of wall data and structural alignment.

## Possible Strategies
1. Assemble source sheets into a coherent plan
2. Calibrate fragments for metric alignment
3. Extract and process wall axes
4. Extrude walls into 3D solids
5. Resolve door positions using wall data

## Retrieved Lessons
- **Sequential Dependencies**: Must execute `stitch_sheets` → `calibrate_east_sheet` → `calibrate_west_sheet` → `calibrate_mosaic` to align fragments (from sequential-processing-complete-floor-plan)
- **Wall Preparation**: Requires `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create wall network (from dependency-fp08-r13)
- **Structural Basis**: Must extrude walls (`extrude_walls`) to generate `wall_solids` before resolving door positions (from dependency-fp08-r06)
- **Critical Dependency**: `resolve_door_positions` requires `wall_solids` as input (from dependency-fp08-r14)

## Execution Checklist
1. **Assemble Plan**  
   - Check: `source_sheets` in inventory  
   - Action: `stitch_sheets` → produces `assembled_plan`

2. **Calibrate Fragments**  
   - Check: `assembled_plan` available  
   - Action: `calibrate_east_sheet` → produces `east_metric`  
   - Action: `calibrate_west_sheet` → produces `west_metric`  
   - Action: `calibrate_mosaic` → produces `metric_mosaic`

3. **Extract Wall Axes**  
   - Check: `metric_mosaic` available  
   - Action: `extract_wall_axes` → produces `wall_axes`

4. **Process Wall Network**  
   - Check: `wall_axes` available  
   - Action: `split_intersections` → produces `split_axes`  
   - Action: `weld_endpoints` → produces `wall_network`

5. **Build Wall Footprints**  
   - Check: `wall_network` available  
   - Action: `build_wall_footprints` → produces `wall_footprints`

6. **Extrude Walls**  
   - Check: `wall_footprints` available  
   - Action: `extrude_walls` → produces `wall_solids`

7. **Resolve Door Positions**  
   - Check: `wall_solids` available  
   - Action: `resolve_door_positions` → produces `door_positions`

8. **Final Publication**  
   - Check: `door_positions` available  
   - Action: `publish` (requires `door_positions` in inventory)

## Cautions
- Missing calibration steps cause alignment errors (from dependency-fp08-r13)
- Incorrect processing order creates invalid wall data (from sequential-processing-complete-floor-plan)
- Requires complete sheet assembly before calibration (from dependency-fp08-r14)
- Insufficient work units for critical operations (from task resources)
- Cannot omit wall extrusion (`extrude_walls`) as it's required for door position resolution (from dependency-fp08-r06)

Current observations and environment feedback always override this skill.