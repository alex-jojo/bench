# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls from the wall network and cutting scheduled openings, leveraging pre-calibrated metrics and assembled plans.

## Possible Strategies
1. Confirm `wall_network` availability from starting_stock
2. Generate `wall_solids` via `extrude_walls`
3. Cut openings in solids using `cut_openings`
4. Verify `walls_with_openings` in inventory
5. Submit via `publish` when requirements are met

## Retrieved Lessons
- **dependency-fp03-r17** validates the sequence: extrude walls first, then cut openings
- **dependency-fp03-r04** confirms extrusion must precede opening cuts
- **calibrate-stitch-process-axes-trace-build** establishes that wall_network is already available in starting_stock

## Execution Checklist
1. Confirm `wall_network` is in starting_stock (present)
2. Execute `extrude_walls` to generate `wall_solids` (requires wall_network)
3. Execute `cut_openings` on resulting `wall_solids` to produce `walls_with_openings`
4. Verify `walls_with_openings` appears in available_outputs
5. Use `publish` only when `walls_with_openings` is confirmed

## Cautions
- Do not repeat `extrude_walls` if `wall_solids` already exists
- Ensure `cut_openings` is executed only after `wall_solids` is confirmed
- Verify work_units availability before executing processing steps
- Do not assume `door_positions` are required unless explicitly needed

Current observations and environment feedback always override this skill.