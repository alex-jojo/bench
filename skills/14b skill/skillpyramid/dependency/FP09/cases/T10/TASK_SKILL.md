# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates (`door_positions`) from source sheets by calibrating fragments, assembling a plan, and resolving door locations within a connected wall network.

## Possible Strategies
1. Calibrate both east and west drawing fragments to establish metric references
2. Stitch fragments into a unified plan
3. Extract and process wall axes
4. Construct a connected wall network
5. Resolve door positions using the completed network

## Retrieved Lessons
- **dependency-fp09-r15**: Resolving door positions requires confirmation of the wall network (`wall_network`) through `weld_endpoints` after axis splitting
- **model-assembly-structural-workflow**: Structural dependencies require fragment calibration before axis extraction and network construction
- **dependency-fp09-r01**: Assembling plans through stitching requires both `east_metric` and `west_metric` outputs

## Execution Checklist
1. **Calibrate drawing fragments**:
   - Execute `calibrate_east_sheet` to produce `east_metric`
   - Execute `calibrate_west_sheet` to produce `west_metric`

2. **Assemble plan**:
   - Use `stitch_sheets` with `east_metric` and `west_metric` to create `assembled_plan`

3. **Process wall geometry**:
   - Run `extract_wall_axes` on `assembled_plan` to get `wall_axes`
   - Execute `split_intersections` to produce `split_axes`

4. **Construct wall network**:
   - Use `weld_endpoints` on `split_axes` to generate `wall_network`

5. **Resolve door positions**:
   - Call `resolve_door_positions` to produce `door_positions`

6. **Submit deliverable**:
   - Use `publish` only when `door_positions` is confirmed in inventory

## Cautions
- Ensure `wall_network` is confirmed before calling `resolve_door_positions`
- Verify no prior processing has already produced required outputs (e.g., check inventory before repeating steps)
- Avoid consuming work units on repeated operations - use `inspect` to confirm inventory state when uncertain
- If `east_metric` is already present in starting_stock, skip `calibrate_east_sheet`

Current observations and environment feedback always override this skill.