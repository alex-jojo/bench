# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve spatial coordinates of scheduled door openings using existing wall network data from a preprocessed floor plan

## Possible Strategies
Leverage preprocessed wall network and split axes data to directly calibrate door positions through the resolve_door_positions tool

## Retrieved Lessons
- dependency-fp05-r01: Confirmed that wall_network data is sufficient for door position resolution when assembled_plan is available
- wall-network-construction: Validated that split_axes and wall_network are prerequisites for accurate coordinate resolution
- dependency-fp05-r15: Demonstrated direct door position resolution from preprocessed plan data without requiring extrusion steps

## Execution Checklist
1. Confirm availability of wall_network and assembled_plan in starting_stock
2. Verify split_axes completeness through inspection
3. Execute resolve_door_positions operation (requires wall_network and assembled_plan)
4. Check for presence of door_positions in available_outputs
5. Submit via publish tool when door_positions is confirmed

## Cautions
- Do not attempt to regenerate wall_network as it may consume work units unnecessarily
- Ensure split_axes are fully processed before position resolution
- Verify door_positions matches scheduled openings in assembled_plan
- Avoid extrusion steps unless wall_solids are explicitly required

Current observations and environment feedback always override this skill.