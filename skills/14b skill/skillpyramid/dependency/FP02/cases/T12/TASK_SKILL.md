# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-model-assembly: Deliver a complete floor-plan model with room floors and walls containing all scheduled door openings.

## Possible Strategies
1. Confirm wall_solids are present (via extrude_walls if needed)
2. Generate walls_with_openings using preprocessed door_positions
3. Construct floor_slabs for room boundaries
4. Validate all required model components are complete

## Retrieved Lessons
- **dependency-fp02-r12**: Assembled plan components require coordinated wall-network and door-position processing
- **generate-walls-with-openings**: Walls_with_openings requires wall_solids + door_positions as prerequisites
- **dependency-fp02-r06**: Wall model construction depends on metric calibration and network topology

## Execution Checklist
1. **Verify wall_solids availability**:
   - If not present, execute `extrude_walls` using existing `wall_footprints` from starting_stock
   - Confirm `wall_solids` appears in inventory (via inspect)

2. **Generate walls_with_openings**:
   - Reuse [generate-walls-with-openings] skill when:
     - `wall_solids` (from extrude_walls) is available
     - `door_positions` (from starting_stock) is confirmed
   - This step produces `walls_with_openings`

3. **Construct floor slabs**:
   - Execute `build_floor_slabs` (no inputs required)
   - Confirm `floor_slabs` appears in inventory

4. **Final validation**:
   - Ensure `walls_with_openings` and `floor_slabs` are in confirmed inventory
   - Verify all starting_stock artifacts (assembled_plan, room_boundaries, etc.) are present
   - Execute `publish` only when all required outputs are confirmed

## Cautions
- Avoid reprocessing already-completed operations like extrude_walls or stitch_sheets
- Verify resource constraints (work_units) before final submission
- Do not repeat operations that would void the candidate (e.g., re-running build_floor_slabs)
- Ensure door_positions are not regenerated if already present in starting_stock

Current observations and environment feedback always override this skill.