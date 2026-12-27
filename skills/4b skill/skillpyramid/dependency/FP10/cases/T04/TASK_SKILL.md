# Wall Opening Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify walls to include scheduled openings by generating full-height wall solids and cutting the openings using available axes and split axes.

## Possible Strategies
1. Use the existing wall network to extrude walls into full-height solids.
2. Leverage split axes for precise cutting of scheduled openings.
3. Ensure sequential processing to avoid redundant steps and resource waste.

## Retrieved Lessons
- Use `extrude_walls` on `wall_network` to generate `wall_solids`.
- Use `cut_openings` on `wall_solids` with `split_axes` to produce `walls_with_openings`.
- Avoid reprocessing already completed steps to conserve resources.

## Execution Checklist
1. Confirm `wall_network` is available (already in starting stock).
2. Execute `extrude_walls` to generate `wall_solids`.
3. Verify `wall_solids` is in available_outputs.
4. Execute `cut_openings` using `split_axes` to produce `walls_with_openings`.
5. Check that `walls_with_openings` is confirmed in available_outputs.
6. Use `publish` to submit the deliverable when all requirements are met.

## Cautions
- Ensure `wall_solids` are generated before cutting openings.
- Verify that all required inputs (`wall_solids`, `split_axes`) are available.
- Do not repeat processing steps that have already been completed.
- Monitor work units to avoid exceeding the resource limit.