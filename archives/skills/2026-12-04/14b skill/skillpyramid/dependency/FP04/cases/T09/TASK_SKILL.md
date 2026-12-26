# Complete Model Assembly Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
3D_MODEL_ASSEMBLY: Generate a complete building model with room boundaries, walls containing scheduled openings, and floor slabs from an assembled plan and source sheets.

## Possible Strategies
Assemble complete models through sequential phases: verify calibration of source fragments, generate wall networks from plan axes, trace room boundaries, position doors, construct floors, and finalize walls with openings.

## Retrieved Lessons
- **building-complete-model-workflow**: Sequential phase approach for model assembly (calibration, wall network, room tracing, door positioning, floor slabs)
- **complete-model-assembly-workflow**: High-level workflow for rooms, walls, and floors with explicit dependency chains
- **dependency-fp04-r19**: Wall model assembly sequence (build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings)
- **dependency-fp04-r09**: Wall solids generation and opening cuts (extrude_walls → cut_openings dependency)
- **dependency-fp04-r16**: Floor slabs and wall openings sequence (build_floor_slabs requires room_boundaries)

## Execution Checklist
1. **Verify assembled_plan calibration** (inspect inventory for metric_mosaic if needed)
2. **Generate wall network**:
   - Extract wall axes (`extract_wall_axes`)
   - Split intersections (`split_intersections`)
   - Weld endpoints into continuous walls (`weld_endpoints`)
3. **Identify room boundaries** (`trace_rooms`)
4. **Prepare wall geometry**:
   - Construct wall footprints (`build_wall_footprints`)
   - Extrude walls to full height (`extrude_walls`)
5. **Position doors**:
   - Locate scheduled openings in model coordinates (`resolve_door_positions`)
6. **Finalize walls**:
   - Cut openings in wall solids (`cut_openings`)
7. **Construct floors**:
   - Build room floor slabs (`build_floor_slabs`)
8. **Validate deliverable**:
   - Confirm presence of `walls_with_openings`, `floor_slabs`, and `room_boundaries`
   - Use `publish` tool to submit complete_model

## Cautions
- Avoid reprocessing already-completed operations (single-use tools void candidates on repeat)
- Ensure `cut_openings` follows `extrude_walls` (requires wall_solids)
- Verify `build_floor_slabs` follows `trace_rooms` (requires room_boundaries)
- Monitor work_units to prevent exhaustion during complex operations
- Do not assume pre-existing `wall_footprints` - build explicitly if missing
- Calibrate fragments only if `metric_mosaic` is missing from inventory

Current observations and environment feedback always override this skill.