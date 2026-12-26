# Resolve Door Positions from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Derive door positions in model coordinates using pre-existing wall network data and spatial calibration fragments.

## Possible Strategies
1. Confirm wall_network and spatial metrics (east_metric/west_metric) are in inventory
2. Execute resolve_door_positions to calculate door positions
3. Validate output presence before submission

## Retrieved Lessons
- **complete-architectural-model-assembly**: Door position resolution is a final step dependent on wall network completeness
- **dependency-fp03-r11**: Wall network preparation (split_intersections, weld_endpoints) is prerequisite for accurate door positioning
- **dependency-fp03-r18**: Sequential processing ensures structural elements precede opening resolution

## Execution Checklist
- [ ] Inspect available_outputs to confirm door_positions is not already present
- [ ] Execute `resolve_door_positions` (requires wall_network and spatial calibration data)
- [ ] Inspect available_outputs to confirm door_positions is now present
- [ ] Use `publish` tool when all required outputs (door_positions) are confirmed

## Cautions
- Requires wall_network and spatial calibration data (east_metric/west_metric) to be in inventory
- Tool is single-use and irreversible - cannot be repeated
- Submission requires explicit verification of door_positions in inventory
- Missing prerequisites voids the candidate

Current observations and environment feedback always override this skill.