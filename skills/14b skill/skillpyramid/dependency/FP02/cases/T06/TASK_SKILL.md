# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `door_positions` (model coordinates of scheduled openings) by leveraging pre-calibrated plan data and existing wall network information.

## Possible Strategies
1. Confirm `assembled_plan` and `metric_mosaic` are available from starting_stock
2. Execute `resolve_door_positions` directly if wall network data is already embedded in `assembled_plan`
3. If wall network requires derivation, first generate `wall_network` via `extract_wall_axes` → `split_intersections` → `weld_endpoints`

## Retrieved Lessons
- **dependency-fp02-r07**: Resolving door positions can be achieved by reusing the wall-opening fabrication workflow, which generates `door_positions` as an intermediate output
- **dependency-fp02-r12**: `resolve_door_positions` must precede `cut_openings` to ensure openings are located before wall modification
- **dependency-fp02-r06**: Wall network derivation (via `split_intersections` → `weld_endpoints`) may be necessary if `assembled_plan` lacks explicit wall connectivity

## Execution Checklist
1. Confirm `assembled_plan` and `metric_mosaic` are in inventory (already present in starting_stock)
2. If wall network is missing:
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`
3. Execute `resolve_door_positions` to produce `door_positions`
4. Verify `door_positions` is in confirmed inventory
5. Use `publish` to submit deliverable

## Cautions
- Avoid redundant processing: If `door_positions` already exists in inventory, skip to step 5
- Ensure `metric_mosaic` calibration aligns with model coordinate system
- Do not repeat `resolve_door_positions` with missing inputs (voids candidate)
- If wall network is missing, derive it first to avoid incomplete door position mapping

Current observations and environment feedback always override this skill.