# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver walls with all scheduled openings cut, leveraging existing wall axes and starting stock to generate the required output `walls_with_openings`.

## Possible Strategies
1. **Extrude Walls**: Use `wall_axes` to generate full-height wall solids (`wall_solids`).  
2. **Cut Openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings`.  
3. **Publish**: Confirm `walls_with_openings` is in the inventory before calling `publish`.

## Retrieved Lessons
- **Extrude Walls**: Requires `wall_axes` (available in starting stock) to generate `wall_solids`.  
- **Cut Openings**: Depends on `wall_solids` (produced by extrude_walls) to finalize walls with openings.  
- **Ordering**: Wall extrusion must precede opening cuts to ensure valid inputs.  

## Execution Checklist
1. **Check Inputs**: Confirm `wall_axes` are available (starting stock includes `wall_axes`).  
2. **Extrude Walls**: Call `extrude_walls` to generate `wall_solids`.  
3. **Verify Wall Solids**: Ensure `wall_solids` are in the inventory before proceeding.  
4. **Cut Openings**: Use `cut_openings` with `wall_solids` to produce `walls_with_openings`.  
5. **Inspect Inventory**: Confirm `walls_with_openings` is in `available_outputs`.  
6. **Publish**: Call `publish` only when all artifacts are confirmed.  

## Cautions
- **Sequential Processing**: `extrude_walls` must occur before `cut_openings` to avoid missing inputs.  
- **No Repeats**: Do not re-run `extrude_walls` or `cut_openings` if outputs are already confirmed.  
- **Resource Limits**: Use work units efficiently (each processing step costs 1 unit).  
- **Inventory Dependency**: Missing `wall_solids` or `walls_with_openings` voids the submission.  

Current observations and environment feedback always override this skill.