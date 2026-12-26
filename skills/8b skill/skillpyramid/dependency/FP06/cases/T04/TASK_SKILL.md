# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by reusing the foundational wall preparation sequence to create full-height wall solids, resolve door positions, and cut openings.

## Possible Strategies
1. Reuse the validated wall preparation sequence to create wall_network, wall_solids, and door_positions
2. Execute cut_openings using resolved door positions and wall solids
3. Verify all required outputs are available before submission

## Retrieved Lessons
- **wall-preparation-sequence**: Provides validated workflow for wall network creation, extrusion, and door position resolution
- **dependency-fp06-r05**: Confirms cut_openings depends on both wall_solids and door_positions
- **dependency-fp06-r08**: Demonstrates axis-based opening resolution through reusable sequence

## Execution Checklist
- [ ] **Inspect** inventory to confirm `assembled_plan`, `metric_mosaic`, `wall_network`, `split_axes`, and `wall_axes` are available
- [ ] **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from `wall_network`
- [ ] **Resolve Door Positions**: Call `resolve_door_positions` to create `door_positions` using `wall_solids` and `metric_mosaic`
- [ ] **Cut Openings**: Execute `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`
- [ ] **Final Inspection**: Verify `walls_with_openings` is in inventory and all prerequisites are met
- [ ] **Publish**: Use `publish` to export the final deliverable

## Cautions
- Ensure `wall_solids` is created before resolving door positions
- Do not repeat steps after completion due to single-use processing rules
- Missing inputs like `wall_solids` or `door_positions` will prevent successful execution
- Verify all required outputs are present before submission
Current observations and environment feedback always override this skill.