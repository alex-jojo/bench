# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using available calibration data and source sheets.

## Possible Strategies
1. Build wall footprints from source sheets
2. Extrude walls into full-height solids
3. Resolve door positions using calibration data
4. Cut openings in wall solids to produce the required output

## Retrieved Lessons
- **Extrude walls before cutting openings** (dependency-fp07-r09): Wall solids must exist before openings can be cut.
- **Sequential processing for complete model** (dependency-fp07-r10): Ensure outputs from each step are available for subsequent operations.
- **Wall openings require extrusion and door resolution** (dependency-fp07-r05): Direct dependency chain for producing walls_with_openings.

## Execution Checklist
1. **Build wall footprints** using `build_wall_footprints` (requires source_sheets from starting stock)
2. **Extrude walls** with `extrude_walls` (requires wall_footprints from step 1)
3. **Resolve door positions** via `resolve_door_positions` (requires west_metric from starting stock)
4. **Cut openings** using `cut_openings` (requires wall_solids from step 2 and door_positions from step 3)
5. **Publish** the final output when `walls_with_openings` is confirmed in inventory

## Cautions
- Ensure all prerequisites are met before each step (e.g., wall_footprints must exist before extrusion)
- Verify west_metric is available for door position resolution
- Monitor work units (12 available, 4 required for core steps)
- Do not skip steps that produce required inputs for subsequent operations

Current observations and environment feedback always override this skill.