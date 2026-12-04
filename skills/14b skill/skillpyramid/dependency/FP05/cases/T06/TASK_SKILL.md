# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions (`door_positions`) by assembling drawing fragments, processing wall axes into a connected network, and locating openings within that network.

## Possible Strategies
1. Assemble drawing fragments into a unified plan
2. Process wall axes into a connected wall network
3. Resolve door positions within the model coordinates using the network

## Retrieved Lessons
- **dependency-fp05-r05**: Door position resolution depends on wall network data preparation
- **dependency-fp05-r15**: Requires prepped wall network for accurate position resolution
- **dependency-fp05-r11**: Starting stock includes calibrated east/west metrics as foundation

## Execution Checklist
1. **Stitch drawing fragments**: Use `stitch_sheets` to register east/west fragments into `assembled_plan` (required if not in starting_stock)
2. **Extract wall axes**: Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`
3. **Split intersections**: Execute `split_intersections` to process `wall_axes` into `split_axes`
4. **Weld endpoints**: Use `weld_endpoints` to join `split_axes` into a connected `wall_network`
5. **Resolve door positions**: Execute `resolve_door_positions` using the prepared `wall_network` to generate `door_positions`
6. **Verify output**: Confirm `door_positions` is present in available_outputs
7. **Publish deliverable**: Use `publish` tool when all required artifacts are confirmed

## Cautions
- Must avoid repeating processing steps already completed in starting_stock
- Wall network preparation requires sequential axis extraction and endpoint welding
- Direct resolution requires validated wall network topology
- Cannot rerun prior steps after completion (single-use processing)
- Ensure `assembled_plan` is validated before proceeding

Current observations and environment feedback always override this skill.