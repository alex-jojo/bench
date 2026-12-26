# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-model-processing: Deliver walls_with_openings by assembling wall footprints, extruding them into solids, resolving door positions, and cutting openings.

## Possible Strategies
1. Generate wall network from assembled_plan if not already present.
2. Build wall footprints from wall network.
3. Extrude footprints into full-height wall solids.
4. Resolve door positions in model coordinates.
5. Cut scheduled openings in wall solids.
6. Submit final output using publish.

## Retrieved Lessons
- **floor-plan-model-assembly-composition**: Sequential execution of wall network creation and extrusion is critical to avoid invalid geometry.
- **dependency-fp06-r16**: Door positioning must precede cutting openings to ensure alignment with model coordinates.
- **dependency-fp06-r20**: Wall footprints must be built before extrusion, and wall_solids are required for both door positioning and opening cuts.

## Execution Checklist
1. **Check for wall_network**:
   - If not present, execute:
     - `extract_wall_axes` on `assembled_plan` → produces `wall_axes`.
     - `split_intersections` on `wall_axes` → produces `split_axes`.
     - `weld_endpoints` on `split_axes` → produces `wall_network`.
2. **Build wall footprints**:
   - Use `build_wall_footprints` (requires `wall_network`) → produces `wall_footprints`.
3. **Extrude walls**:
   - Use `extrude_walls` on `wall_footprints` → produces `wall_solids`.
4. **Resolve door positions**:
   - Use `resolve_door_positions` on `wall_solids` → produces `door_positions`.
5. **Cut openings**:
   - Use `cut_openings` on `wall_solids` and `door_positions` → produces `walls_with_openings`.
6. **Submit deliverable**:
   - Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- Avoid repeating processing operations (single-use rule).
- Ensure `wall_solids` are available before resolving door positions or cutting openings.
- Verify `door_positions` are resolved before final cutting step.
- If `wall_network` is missing, generate it using `extract_wall_axes` → `split_intersections` → `weld_endpoints` sequence.
- Publication requires `walls_with_openings` in inventory; do not call `publish` prematurely.

Current observations and environment feedback always override this skill.