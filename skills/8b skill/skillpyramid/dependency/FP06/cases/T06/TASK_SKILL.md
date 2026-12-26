# Door Position Resolution Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using calibrated fragments and wall preparation sequence outputs.

## Possible Strategies
1. Confirm prerequisite artifacts (assembled_plan, metric_mosaic) from starting stock
2. Execute wall preparation sequence to generate door_positions
3. Validate output presence before final publication

## Retrieved Lessons
- Use wall-preparation-sequence to handle axis extraction, welding, and opening resolution (dependency-fp06-r13)
- Ensure metric alignment with calibrate_mosaic before wall preparation (dependency-fp06-r01)
- Avoid redundant processing by reusing sequence outputs (dependency-fp06-r10)

## Execution Checklist
- [ ] Inspect available_outputs to confirm assembled_plan and metric_mosaic are present
- [ ] Execute `extract_wall_axes` to generate wall_axes
- [ ] Run `split_intersections` to create split_axes
- [ ] Call `extrude_walls` for wall_solids
- [ ] Use `cut_openings` to produce walls_with_openings
- [ ] Trigger `resolve_door_positions` to locate openings in model coordinates
- [ ] Inspect inventory to verify door_positions is available
- [ ] Publish deliverable using `publish` tool when all requirements are met

## Cautions
- Requires assembled_plan and metric_mosaic from starting stock
- Must avoid repeating completed processing steps
- Limited work units (12) require optimized sequence ordering
- Ensure remaining_calls > 0 before submission