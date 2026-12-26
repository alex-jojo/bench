# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls from existing wall axes and cutting scheduled openings, ensuring alignment with pre-existing plan fragments.

## Possible Strategies
1. Use `extrude_walls` on `wall_axes` (from starting_stock) to produce `wall_solids`.
2. Apply `cut_openings` to `wall_solids` to create `walls_with_openings`.
3. Verify all required outputs are confirmed in `available_outputs` before publishing.

## Retrieved Lessons
- **dependency-fp06-r16**: Sequential wall processing (`extrude_walls` → `cut_openings`) ensures structural integrity.
- **dependency-fp06-r09**: `cut_openings` is mandatory for integrating door openings into walls.
- **complete-model-construction**: Validate intermediate outputs (`wall_solids`, `walls_with_openings`) against the target deliverable.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_axes` and `split_axes` are available (from starting_stock).
2. **Generate Wall Solids**: 
   - If `wall_solids` is not in `available_outputs`, execute `extrude_walls` on `wall_axes`.
3. **Cut Openings**: 
   - If `walls_with_openings` is not confirmed, run `cut_openings` on `wall_solids`.
4. **Validate Outputs**: Ensure `walls_with_openings` is in `available_outputs` and all required artifacts are present.
5. **Publish**: Call `publish` only when `walls_with_openings` and other required outputs (e.g., `room_boundaries`, `floor_slabs`) are confirmed.

## Cautions
- **Order Dependency**: `extrude_walls` must precede `cut_openings`; reverse order invalidates `walls_with_openings`.
- **Alignment Check**: Ensure `split_axes` (from starting_stock) align with `wall_axes` to avoid misplacement of openings.
- **Resource Limits**: Monitor work units; `cut_openings` consumes 1 unit, so plan accordingly.
- **Inventory Verification**: Do not publish until all artifacts (e.g., `room_boundaries`, `floor_slabs`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.