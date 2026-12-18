# Create Walls with Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall footprints, resolving door positions, and cutting openings using calibrated plan data.

## Possible Strategies
1. Confirm wall_solids existence via inspect (required for cut_openings)
2. Resolve door positions using existing axes data
3. Execute cut_openings with wall_solids and door_positions

## Retrieved Lessons
- **Extrusion dependency**: wall_solids must exist before cut_openings (from dependency-fp06-r04)
- **Position resolution**: door_positions require wall_axes and split_axes (from dependency-fp06-r05)
- **Calibration foundation**: metric_mosaic provides necessary alignment for openings (from dependency-fp06-r16)

## Execution Checklist
- [ ] **Inspect inventory** to confirm wall_solids availability
- [ ] **Resolve door positions** using wall_axes and split_axes
- [ ] **Cut openings** in wall_solids with resolved door positions
- [ ] **Verify** walls_with_openings is in inventory before publishing

## Cautions
- Requires wall_solids input not explicitly listed in starting_stock
- Depends on correct axis calibration from metric_mosaic
- Cannot proceed without door_positions or wall_solids
- Submission requires all artifacts (walls_with_openings, room_boundaries, floor_slabs) per complete-model-sequence

Current observations and environment feedback always override this skill.