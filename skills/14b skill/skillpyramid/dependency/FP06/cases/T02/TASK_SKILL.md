# Door Position Scheduling

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using pre-assembled wall networks and calibrated geometry.

## Possible Strategies
Leverage existing wall_network and metric_mosaic from starting_stock to directly execute resolve_door_positions without redundant processing.

## Retrieved Lessons
- floor-plan-model-assembly-composition: Sequential execution of wall network creation and door positioning
- dependency-fp06-r14: Shared wall network dependencies for coordinate resolution
- wall-axis-network-construction: Prerequisite for accurate position calculations
- dependency-fp06-r09: Direct linkage between door positioning and metric calibration

## Execution Checklist
1. Confirm wall_network and assembled_plan are present in starting_stock (already confirmed)
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions is in confirmed inventory
4. Use publish to submit deliverable when door_positions is confirmed

## Cautions
- Avoid recalibrating existing metric_mosaic unless explicitly required
- Do not reprocess wall_network if already present in starting_stock
- Ensure resolve_door_positions is the final processing step before submission
- Verify door_positions is confirmed in inventory before using publish

Current observations and environment feedback always override this skill.