# Door Position Resolution via Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by calibrating source sheets, constructing wall networks, and executing a standardized wall openings workflow.

## Possible Strategies
1. Calibrate source sheets to create a metric-aligned plan
2. Extract and process wall geometry into a continuous network
3. Execute the wall openings workflow to generate door positions
4. Verify outputs before final submission

## Retrieved Lessons
- Use `calibrate_east_sheet` and `calibrate_west_sheet` to create metric-aligned fragments when source_sheets are available
- Stitch calibrated fragments with `stitch_sheets` to form an assembled_plan
- Extract wall axes with `extract_wall_axes`, split at intersections with `split_intersections`, and weld endpoints with `weld_endpoints` to create wall_network
- Reuse the canonical wall-openings-workflow to generate door_positions from wall_network

## Execution Checklist
- [ ] Confirm `source_sheets` in inventory
- [ ] Calibrate east/west fragments with `calibrate_east_sheet`/`calibrate_west_sheet` if missing
- [ ] Stitch fragments with `stitch_sheets` to produce `assembled_plan`
- [ ] Extract wall axes with `extract_wall_axes` → `wall_axes`
- [ ] Split axes at intersections with `split_intersections` → `split_axes`
- [ ] Weld endpoints with `weld_endpoints` → `wall_network`
- [ ] Execute wall-openings-workflow: 
  - `extrude_walls` → `wall_solids`
  - `resolve_door_positions` → `door_positions`
  - `cut_openings` → `walls_with_openings`
- [ ] Verify `door_positions` in available_outputs
- [ ] Submit with `publish` when all required outputs are confirmed

## Cautions
- Requires complete calibration of source sheets before wall processing
- Cannot reuse `walls_with_openings` if already produced
- Work units must cover calibration, wall processing, and door positioning steps
- Submission only valid when `door_positions` is confirmed in inventory

Current observations and environment feedback always override this skill.