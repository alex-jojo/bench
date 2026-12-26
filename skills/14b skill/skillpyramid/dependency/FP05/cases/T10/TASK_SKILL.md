# Door Position Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate-resolution task to deliver `door_positions` by constructing a validated wall network from source sheets and resolving scheduled openings in model coordinates.

## Possible Strategies
1. Assemble drawing fragments into a unified plan
2. Extract and process wall axes into a connected network
3. Generate wall solids and resolve door positions
4. Confirm deliverable completeness before submission

## Retrieved Lessons
- **dependency-fp05-r15**: Resolving door positions requires a pre-constructed wall network derived from `wall_axes` and `assembled_plan`
- **dependency-fp05-r01**: Calibration of drawing fragments (east/west sheets) is prerequisite for coordinate resolution when metrics are not in starting_stock
- **dependency-fp05-r10**: Wall network construction depends on properly assembled source sheets and validated `wall_axes`

## Execution Checklist
1. [Inspect] Confirm source_sheets are available in starting_stock
2. [Stitch Sheets] Use `stitch_sheets` to assemble fragments into `assembled_plan` if not already present
3. [Extract Axes] Execute `extract_wall_axes` to generate `wall_axes` from assembled plan
4. [Split Intersections] Apply `split_intersections` to `wall_axes` to create `split_axes`
5. [Weld Endpoints] Use `weld_endpoints` on `split_axes` to produce validated `wall_network`
6. [Extrude Walls] Generate `wall_solids` using `extrude_walls` from `wall_network`
7. [Resolve Positions] Execute `resolve_door_positions` to produce required `door_positions`
8. [Publish] Use `publish` only when `door_positions` is confirmed in available_outputs

## Cautions
- Avoid recalibrating sheets if `assembled_plan` is already in starting_stock
- Ensure `wall_network` is fully validated before extruding walls
- Verify `door_positions` matches scheduled openings in model coordinates
- Do not skip `split_intersections` → `weld_endpoints` sequence in wall network construction
- Confirm all intermediate outputs (`wall_network`, `wall_solids`) are present before resolving door positions

Current observations and environment feedback always override this skill.