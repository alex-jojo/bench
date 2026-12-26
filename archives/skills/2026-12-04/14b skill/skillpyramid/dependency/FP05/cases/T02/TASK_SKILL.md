# Door Position Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for a floor plan deliverable using pre-prepared wall network data

## Possible Strategies
Leverage the pre-existing wall network and split axes data to map scheduled openings to model coordinates through the resolve_door_positions operation. Prioritize using already-confirmed outputs from starting_stock to minimize processing calls.

## Retrieved Lessons
- Wall network preparation establishes connected geometry required for accurate position mapping
- Door position resolution depends on complete split_axes data from prior processing
- Calibration fragments (east_metric/west_metric) should only be recalibrated if missing from starting_stock

## Execution Checklist
1. [Inspect] Confirm wall_network and split_axes are present in available_outputs
2. [Resolve Door Positions] Execute resolve_door_positions using existing wall network data
3. [Verify Output] Confirm door_positions is in available_outputs
4. [Publish] Use publish tool when door_positions is confirmed and all required resources are available

## Cautions
- Ensure wall_network is fully connected before position resolution
- Verify split_axes completeness for accurate coordinate mapping
- Avoid recalibrating fragments if east_metric/west_metric already exist in starting_stock
- Do not repeat processing steps already confirmed in starting_stock
- Only use resolve_door_positions when wall_network is available and validated

Current observations and environment feedback always override this skill.