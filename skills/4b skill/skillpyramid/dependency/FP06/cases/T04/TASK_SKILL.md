# Cut Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from the wall_network and cutting scheduled openings, leveraging existing outputs to minimize calls and resource usage.

## Possible Strategies
1. **Confirm availability of wall_solids**: If not present, use `extrude_walls` on the available `wall_network` to generate `wall_solids`.  
2. **Apply `cut_openings`**: Use the generated or existing `wall_solids` to create `walls_with_openings` by cutting scheduled openings.  
3. **Validate output**: Ensure `walls_with_openings` is in the confirmed inventory before proceeding to publication.

## Retrieved Lessons
- **`extrude_walls`**: Generates full-height wall solids from the wall_network (required for cutting openings).  
- **`cut_openings`**: Directly produces `walls_with_openings` when applied to `wall_solids`.  
- **Resource efficiency**: Prioritize steps that reuse starting_stock outputs (e.g., `wall_network`) to conserve work_units and calls.  

## Execution Checklist
1. **Inspect inventory**: Verify if `wall_solids` are present in the confirmed outputs.  
   - If yes: Proceed to step 3.  
   - If no: Execute `extrude_walls` (costs 1 work_unit) to generate `wall_solids`.  
2. **Apply `cut_openings`**: Use `wall_solids` (or existing ones) to generate `walls_with_openings` (costs 1 work_unit).  
3. **Confirm output**: Ensure `walls_with_openings` is in the inventory.  
4. **Publish**: Use the `publish` tool only when all artifacts (including `walls_with_openings`) are confirmed.  

## Cautions
- **Resource limits**: Monitor work_units (start with 12) and calls (start with 14) to avoid exceeding thresholds.  
- **Single-use processing**: Do not repeat `extrude_walls` or `cut_openings` once executed.  
- **Dependency checks**: Ensure `wall_solids` are available before cutting openings; skipping this step may invalidate the final output.  
- **Starting_stock leverage**: Use pre-existing outputs like `wall_network` to minimize redundant processing.  

Current observations and environment feedback always override this skill.