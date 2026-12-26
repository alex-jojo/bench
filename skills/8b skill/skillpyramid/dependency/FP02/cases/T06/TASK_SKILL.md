# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using an assembled plan and metric calibration, ensuring all prerequisite steps are completed.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available from starting stock
2. Prepare wall network using `extract_wall_axes`, `split_intersections`, and `weld_endpoints`
3. Generate wall solids with `extrude_walls`
4. Resolve door positions using `resolve_door_positions` with wall network and plan data
5. Confirm `door_positions` is available before submission

## Retrieved Lessons
- **Calibration First** (from dependency-fp02-r01): `calibrate_mosaic` must precede axis extraction for metric alignment
- **Sequential Wall Preparation** (from wall-openings-preparation): `extrude_walls` → `cut_openings` → `resolve_door_positions` dependency chain
- **Network Foundation** (from dependency-fp02-r09): `split_intersections` and `weld_endpoints` create required wall network for door positioning

## Execution Checklist
1. **Verify Inventory**: Confirm `assembled_plan` and `metric_mosaic` are in available_outputs
2. **Prepare Wall Network**:
   - Execute `extract_wall_axes` if `wall_axes` is missing
   - Run `split_intersections` if `split_axes` is missing
   - Perform `weld_endpoints` if `wall_network` is missing
3. **Generate Wall Solids**:
   - Call `extrude_walls` to produce `wall_solids` (required for openings)
4. **Resolve Door Positions**:
   - Execute `resolve_door_positions` using `assembled_plan` and `wall_network`
   - Confirm `door_positions` appears in available_outputs
5. **Submit Deliverable**:
   - Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Missing `wall_network` or `metric_mosaic` will block door position resolution
- Repeating steps after successful execution voids the candidate
- Ensure all prerequisite outputs (wall_solids, split_axes) are present before resolving positions
- Starting stock includes `assembled_plan` and `metric_mosaic` but may require calibration validation

Current observations and environment feedback always override this skill.