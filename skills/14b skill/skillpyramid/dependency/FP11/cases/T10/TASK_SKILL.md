# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by assembling drawing fragments, calibrating metrics, extracting structural axes, and identifying room boundaries.

## Possible Strategies
1. Calibrate east/west fragments to align metrics
2. Stitch source sheets into a common frame
3. Extract and process wall axes through intersection splitting
4. Identify room boundaries using wall networks
5. Locate scheduled openings in model coordinates via resolve_door_positions

## Retrieved Lessons
- **dependency-fp11-r12**: Requires wall axes extraction, intersection splitting, and room boundary generation before resolving door positions
- **dependency-fp11-r03**: Confirmed that calibrating fragments (east/west), stitching sheets, and generating room boundaries are prerequisites for door position resolution
- **dependency-fp11-r18**: Highlights that wall network completeness is critical before resolving door positions

## Execution Checklist
1. **Inspect** to confirm source_sheets availability in inventory
2. **Calibrate east_sheet** (if east_metric not already present)
3. **Calibrate west_sheet** (if west_metric not already present)
4. **Stitch_sheets** to produce assembled_plan (requires source_sheets, east_metric, west_metric)
5. **Extract_wall_axes** from assembled_plan
6. **Split_intersections** to process wall axes
7. **Trace_rooms** to generate room_boundaries
8. **Resolve_door_positions** to map openings to model coordinates
9. **Publish** when door_positions is confirmed in inventory

## Cautions
- Avoid re-running calibration steps if east_metric/west_metric already exist in inventory
- Ensure wall network completeness before resolving door positions (check for self-intersections or gaps)
- Verify all required outputs (assembled_plan, room_boundaries) are present before executing resolve_door_positions
- Do not proceed with resolve_door_positions without confirmed split_axes output
- Final submission requires door_positions in inventory; inspect before publishing

Current observations and environment feedback always override this skill.