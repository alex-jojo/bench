# Wall Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with scheduled openings by executing the validated wall preparation sequence to generate `walls_with_openings`.

## Possible Strategies
1. Reuse the validated `wall-preparation-sequence` to generate required intermediate outputs.
2. Confirm prerequisites (`assembled_plan`, `metric_mosaic`) are present.
3. Execute sequential processing to produce `walls_with_openings`.

## Retrieved Lessons
- **wall-preparation-sequence**: Provides full wall preparation pipeline including door position resolution and opening cuts.
- **dependency-fp06-r05**: Confirms `cut_openings` depends on `wall_solids` and `door_positions` from prior steps.
- **dependency-fp06-r08**: Validates reuse of foundational sequence for openings workflow.

## Execution Checklist
- **Check Prerequisites**: Confirm `assembled_plan` and `metric_mosaic` are in inventory.
- **Execute Wall Preparation**: Run `wall-preparation-sequence` to generate:
  - `wall_network` (from `extract_wall_axes` → `split_intersections` → `weld_endpoints`)
  - `wall_footprints` (from `build_wall_footprints`)
  - `wall_solids` (from `extrude_walls`)
  - `door_positions` (from `resolve_door_positions`)
  - `walls_with_openings` (from `cut_openings`)
- **Verify Output**: Confirm `walls_with_openings` is in inventory.
- **Submit Deliverable**: Use `publish` to export the final output.

## Cautions
- **Resource Limits**: Monitor work units (12 available) and remaining calls (14).
- **Single-Use Rule**: Avoid repeating completed operations like `cut_openings`.
- **Dependency Chain**: Ensure `door_positions` and `wall_solids` are available before `cut_openings`.
- **Inventory Validation**: Always check `available_outputs` after each step to avoid missing prerequisites.

Current observations and environment feedback always override this skill.