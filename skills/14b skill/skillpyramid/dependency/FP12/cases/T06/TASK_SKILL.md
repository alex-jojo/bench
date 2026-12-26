# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for a floor-plan model using pre-assembled plan data and metric calibration.

## Possible Strategies
1. Verify assembled_plan and metric_mosaic availability
2. Ensure wall network or room boundary data is present (generate if missing)
3. Execute resolve_door_positions using calibrated plan data
4. Confirm door_positions in inventory
5. Publish deliverable

## Retrieved Lessons
- **complete-model-assembly-workflow**: Provides context for synchronized model assembly dependencies
- **dependency-fp12-r07**: Highlights need to resolve door positions after wall network construction
- **dependency-fp12-r18**: Shows metric calibration dependencies for door position accuracy

## Execution Checklist
1. **Verify Precondition Artifacts**:
   - Confirm `assembled_plan` and `metric_mosaic` are in confirmed inventory (from starting_stock)
   - If `wall_network` or `room_boundaries` are missing:
     - Execute `extract_wall_axes` on `assembled_plan` to generate wall axes
     - Execute `split_intersections` to create split axes
     - Execute `weld_endpoints` to produce `wall_network`
     - Execute `trace_rooms` to derive `room_boundaries`

2. **Execute Position Resolution**:
   - Run `resolve_door_positions` using the calibrated `assembled_plan` and `metric_mosaic` (and generated `wall_network`/`room_boundaries` if needed)

3. **Final Validation**:
   - Confirm `door_positions` is in confirmed inventory
   - Ensure no unresolved dependencies remain (e.g., incomplete wall network or uncalibrated metrics)

4. **Publish Deliverable**:
   - Use `publish` only when `door_positions` is confirmed in inventory

## Cautions
- Requires careful validation of geometric dependencies; avoid redundant processing of already calibrated metrics
- Ensure wall network completeness before position resolution
- If `wall_network` or `room_boundaries` are missing, avoid assuming they are implicitly included in `assembled_plan`
- Respect work unit limits (12 available) and call budget (14 remaining)

Current observations and environment feedback always override this skill.