# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-coordinate-resolution: Locate scheduled door openings in model coordinates using existing wall network and axes data

## Possible Strategies
Leverage preprocessed wall_network and split_axes data to directly resolve door positions through the resolve_door_positions tool, avoiding redundant calibration or sheet-stitching steps

## Retrieved Lessons
- dependency-fp02-r01: Wall network processing enables door position resolution through direct axis analysis
- dependency-fp02-r07: Door positions are an intermediate output of the walls-with-openings workflow
- dependency-fp02-r12: Model assembly prerequisites confirm wall_network and split_axes as sufficient inputs

## Execution Checklist
1. Confirm wall_network and split_axes are present in starting_stock (already available)
2. Execute resolve_door_positions (requires no inputs, produces door_positions)
3. Verify door_positions appears in available_outputs
4. Use publish tool when door_positions is confirmed in inventory

## Cautions
- Do not repeat resolve_door_positions - it is single-use and voids the candidate
- Ensure wall_network is fully processed before execution
- No need to recalibrate sheets or reassemble plan - starting_stock already includes assembled_plan and metric_mosaic

Current observations and environment feedback always override this skill.