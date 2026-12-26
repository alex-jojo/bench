# Deliver Door Positions from Source Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from fragmented source sheets through sequential calibration, assembly, and wall network processing.

## Possible Strategies
1. Calibrate east and west fragments to create a unified coordinate system
2. Stitch calibrated fragments into an assembled plan
3. Extract and split wall axes to create a structured network
4. Weld endpoints to form continuous wall networks
5. Resolve door positions using the wall network

## Retrieved Lessons
- **Calibration First**: Must calibrate both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching
- **Sequential Dependencies**: Wall axes extraction (`extract_wall_axes`) and intersection splitting (`split_intersections`) are prerequisites for endpoint welding
- **Network Required**: Door position resolution (`resolve_door_positions`) requires a valid wall network (`weld_endpoints` output)
- **Publication Guardrail**: `publish` is only valid when `door_positions` is available in inventory

## Execution Checklist
- Confirm `source_sheets` is in starting_stock
- Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`
- Run `stitch_sheets` to create `assembled_plan`
- Perform `extract_wall_axes` to generate `wall_axes`
- Execute `split_intersections` to produce `split_axes`
- Run `weld_endpoints` to create `wall_network`
- Call `resolve_door_positions` using `wall_network` to generate `door_positions`
- Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Missing any intermediate output (e.g., `assembled_plan`, `wall_network`) will block door position resolution
- Single-use operations cannot be repeated - ensure all steps are executed once
- Publication fails if `door_positions` is not available in inventory
- Work units are limited (12 available) - optimize step order to avoid overuse
- Do not skip calibration or network creation steps even if door positions appear directly available

Current observations and environment feedback always override this skill.