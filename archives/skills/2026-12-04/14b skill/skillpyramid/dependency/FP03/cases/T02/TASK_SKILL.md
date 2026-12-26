# Resolve Door Positions from Floor Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract door_positions (model coordinates of scheduled openings) from an assembled floor plan with pre-calibrated fragments and processed wall axes

## Possible Strategies
Leverage pre-existing calibration and wall axis processing to directly resolve door positions without reprocessing earlier steps

## Retrieved Lessons
- dependency-fp03-r06: Requires calibration-stitching workflow completion before door position resolution
- calibrate-stitch-process-axes-trace-build: Ensures wall_network and split_axes integrity through calibration workflow

## Execution Checklist
1. Confirm assembled_plan and split_axes are in starting_stock (already available)
2. Execute resolve_door_positions (requires no inputs, produces door_positions)
3. Verify door_positions appears in available_outputs
4. Use publish tool when door_positions is confirmed

## Cautions
- Ensure east_metric and west_metric calibration data are already present (they are in starting_stock)
- Do not reprocess wall_network or split_axes - they are already validated
- Avoid extruding walls or cutting openings (unnecessary for this deliverable)
- Verify resolve_door_positions is the only required processing step

Current observations and environment feedback always override this skill.