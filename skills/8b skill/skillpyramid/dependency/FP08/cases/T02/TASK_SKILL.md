# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing plan calibration and wall network data to fulfill architectural deliverables.

## Possible Strategies
1. Verify availability of required inputs: `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_network`
2. Construct wall footprints from existing network data
3. Extrude walls to create full-height solids
4. Resolve door positions using wall solids and spatial relationships
5. Validate output completeness before submission

## Retrieved Lessons
- **dependency-fp08-r16**: Use of `assembled_plan` and `metric_mosaic` for calibration
- **dependency-fp08-r20**: Sequential processing for model assembly requires wall extrusion before door resolution
- **complete-model-assembly-workflow**: Integration of wall networks and split axes is critical for spatial alignment

## Execution Checklist
1. **Input Verification**:
   - Confirm `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_network` are in inventory
   - Check `wall_footprints` is not present (required for wall extrusion)

2. **Wall Foundation**:
   - Execute `build_wall_footprints` to generate `wall_footprints` from existing network data

3. **Wall Extrusion**:
   - Run `extrude_walls` using `wall_footprints` and `wall_network` to produce `wall_solids`

4. **Door Resolution**:
   - Call `resolve_door_positions` with `wall_solids` to generate `door_positions`

5. **Final Validation**:
   - Confirm `door_positions` is in inventory
   - Use `inspect` to verify remaining resources and operation history
   - Execute `publish` when all required outputs are confirmed

## Cautions
- Avoid redundant processing of completed operations (e.g., do not re-extrude walls if `wall_solids` already exists)
- Ensure `wall_footprints` is created before wall extrusion
- Monitor work unit consumption: this workflow requires 3 operations (build_wall_footprints, extrude_walls, resolve_door_positions) costing 3 work units
- Submission requires all artifacts (`door_positions`) to be in inventory

Current observations and environment feedback always override this skill.