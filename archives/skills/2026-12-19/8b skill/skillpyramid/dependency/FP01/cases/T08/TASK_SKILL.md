# Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms by sequentially processing wall structures and calibration data, ensuring all prerequisites are met before final submission.

## Possible Strategies
1. **Calibration First**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare fragments, then stitch them into an assembled plan.
2. **Wall Network Creation**: Extract wall axes, split intersections, and weld endpoints to form a coherent wall network.
3. **Structural Definition**: Extrude walls into solids, resolve door positions, and cut openings to define room boundaries.
4. **Floor Slab Construction**: Trace rooms to establish boundaries, then build floor slabs using the validated spatial data.
5. **Final Submission**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **Wall Solids Dependency** (from `dependency-fp01-r15`): `build_floor_slabs` requires `wall_solids` as a prerequisite. Ensure `extrude_walls` is executed before proceeding.
- **Construction Sequence** (from `dependency-fp01-r20`): `weld_endpoints → trace_rooms → build_floor_slabs` is critical for spatial coherence.
- **Layered Workflow** (from `hierarchical-model-completion-workflow`): Calibration, wall processing, and structural definition must precede floor slab generation.

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare metric data.  
   - Stitch fragments with `stitch_sheets` to create `assembled_plan`.  

2. **Extract Wall Axes**  
   - Run `extract_wall_axes` to generate `wall_axes`.  
   - Split intersections with `split_intersections` to produce `split_axes`.  

3. **Form Wall Network**  
   - Weld endpoints using `weld_endpoints` to create `wall_network`.  

4. **Generate Wall Solids**  
   - Extrude walls with `extrude_walls` to produce `wall_solids`.  
   - Resolve door positions via `resolve_door_positions` to generate `door_positions`.  
   - Cut openings in walls using `cut_openings` to create `walls_with_openings`.  

5. **Define Room Boundaries**  
   - Trace rooms with `trace_rooms` to obtain `room_boundaries`.  

6. **Build Floor Slabs**  
   - Execute `build_floor_slabs` to generate `floor_slabs` after confirming `wall_solids` and `room_boundaries` are present.  

7. **Submit Deliverable**  
   - Use `publish` only when `floor_slabs` is confirmed in the inventory and all resource constraints are satisfied.  

## Cautions
- **Single-Use Operations**: Repeating any step (e.g., `weld_endpoints`) after completion voids the workflow.  
- **Resource Limits**: Monitor work units (12 available) and remaining calls (14) to avoid exceeding constraints.  
- **Prerequisite Checks**: Ensure `wall_solids` and `room_boundaries` are present before invoking `build_floor_slabs`.  
- **Calibration Dependency**: Skipping calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) may invalidate metric-based calculations.  

Current observations and environment feedback always override this skill.