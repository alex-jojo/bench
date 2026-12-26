# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with calibrated walls and resolved door openings by executing missing construction steps in optimal order.

## Possible Strategies
1. Verify starting stock completeness and identify missing components
2. Generate wall solids from footprints and extrude walls
3. Create floor slabs and resolve door positions for openings
4. Finalize model assembly with required artifacts

## Retrieved Lessons
- **Wall Extrusion Dependency**: `extrude_walls` must precede `cut_openings` (dependency-fp03-r16)
- **Floor Slab Requirement**: `build_floor_slabs` is mandatory for complete model (dependency-fp03-r19)
- **Door Position Integration**: `resolve_door_positions` must occur before `cut_openings` (dependency-fp03-r03)
- **Sequential Processing**: Critical steps must follow `build_wall_footprints → extrude_walls → trace_rooms → build_floor_slabs → cut_openings` (dependency-fp03-r09)

## Execution Checklist
1. **Inventory Check**: Confirm `assembled_plan`, `room_boundaries`, `wall_network` are present (starting stock)
2. **Wall Solids Generation**: 
   - If `wall_solids` missing, execute `extrude_walls` from `wall_footprints` (starting stock)
3. **Floor Slab Creation**: 
   - Execute `build_floor_slabs` to produce `floor_slabs` (required for complete_model)
4. **Door Openings Resolution**: 
   - Execute `cut_openings` using `wall_solids` and `door_positions` (starting stock)
5. **Final Validation**: 
   - Confirm `floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan` are present
   - Execute `publish` when all required outputs are available

## Cautions
- Resource limits restrict parallel operations; prioritize critical steps first
- Do not repeat completed processing (e.g., `resolve_door_positions` after `door_positions` is already generated)
- Ensure calibration steps are completed before final assembly (though not required in this workflow)
- Monitor work units: `extrude_walls` (1), `build_floor_slabs` (1), `cut_openings` (1) consume 3 units

Current observations and environment feedback always override this skill.