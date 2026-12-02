# Floor-Plan Assembly and Publication Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver a `complete_model` containing room floors, walls with scheduled openings, and validated spatial relationships.

## Possible Strategies
1. Calibrate and stitch drawing fragments to form a unified plan
2. Construct wall networks through axis extraction and endpoint welding
3. Resolve door positions before wall cutting operations
4. Generate floor slabs after confirming room boundaries
5. Verify all required outputs before final publication

## Retrieved Lessons
- **floor-plan-assembly-publication-workflow**: Confirms the sequence: stitch sheets → extract/split/weld walls → resolve door positions → extrude walls → cut openings → trace rooms → build floors → publish
- **dependency-fp01-r11**: Highlights that wall processing (extrude → resolve → cut) is mandatory for `walls_with_openings`
- **dependency-fp01-r08**: Demonstrates that `floor_slabs` alone are insufficient without `walls_with_openings`
- **dependency-fp01-r09**: Validates the wall-processing sequence as critical for structural integrity
- **dependency-fp01-r13**: Establishes that `resolve_door_positions` depends on a completed `wall_network`

## Execution Checklist
1. **Verify Starting Stock**: Confirm `source_sheets` are available (provided in task context)
2. **Stitch Fragments**: Use `stitch_sheets` to produce `assembled_plan` if not already in inventory
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes` (required for network construction)
4. **Split Intersections**: Execute `split_intersections` to produce `split_axes` (prerequisite for welding)
5. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network` (enables door positioning)
6. **Resolve Door Positions**: Call `resolve_door_positions` to generate `door_positions` (required for wall cutting)
7. **Extrude Walls**: Run `extrude_walls` to create `wall_solids` (base for openings)
8. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings` (required for final model)
9. **Trace Rooms**: Use `trace_rooms` to generate `room_boundaries` (enables floor slab creation)
10. **Build Floor Slabs**: Run `build_floor_slabs` to produce `floor_slabs`
11. **Validate Inventory**: Confirm presence of `walls_with_openings`, `floor_slabs`, and `assembled_plan`
12. **Publish Model**: Use `publish` tool only when all required outputs are confirmed

## Cautions
- Do not repeat calibration steps (e.g., `calibrate_east_sheet`) after initial execution
- Verify `work_units` availability before extruding walls (requires 1 work unit)
- `resolve_door_positions` must precede `cut_openings` to ensure accurate openings
- Maintain inventory consistency: Reusing outputs from `starting_stock` avoids redundant processing
- Publication fails if `walls_with_openings` or `floor_slabs` are missing from inventory
- Avoid submitting before `room_boundaries` are confirmed through `trace_rooms`

Current observations and environment feedback always override this skill.