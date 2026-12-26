# Resolve Door Position Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates for floor-plan deliverables when `assembled_plan` and `metric_mosaic` are already available in starting_stock.

## Possible Strategies
Follow the confirmed workflow from dependency-fp08-r14: Use `resolve_door_positions` directly after confirming `assembled_plan` and `metric_mosaic` are available, as these are already provided in starting_stock. No need to reprocess wall geometry unless explicitly required.

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Confirms `assembled_plan` and `metric_mosaic` are foundational for model alignment.
- **dependency-fp08-r14**: Emphasizes `resolve_door_positions` must precede `cut_openings`, but this task only requires the former.
- **dependency-fp08-r01**: Shows `assembled_plan` suffices for door position resolution without needing fragment-specific calibration.

## Execution Checklist
1. Confirm `assembled_plan` and `metric_mosaic` are in starting_stock (already provided).
2. Execute `resolve_door_positions` to generate `door_positions`.
3. Verify `door_positions` appears in `available_outputs`.
4. Use `publish` to submit the deliverable once `door_positions` is confirmed.

## Cautions
- Do not attempt to reprocess wall geometry (e.g., `extract_wall_axes`) unless `assembled_plan` lacks necessary details.
- Avoid calling `cut_openings` or `extrude_walls` as they are unrelated to this deliverable.
- Ensure `resolve_door_positions` is called only once to prevent voiding the candidate.

Current observations and environment feedback always override this skill.