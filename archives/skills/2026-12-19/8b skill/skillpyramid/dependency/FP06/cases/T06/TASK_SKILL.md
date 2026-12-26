# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` from available `assembled_plan` and `metric_mosaic` artifacts, then finalize the work order through publication.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are in inventory
2. Execute `resolve_door_positions` to create `door_positions`
3. Use `publish` to export the deliverable

## Retrieved Lessons
- **complete-model-sequence**: Direct tool invocation for door position resolution is critical
- **dependency-fp06-r06**: Missing `resolve_door_positions` causes publication failure
- **dependency-fp06-r01**: `assembled_plan` provides foundational wall data

## Execution Checklist
- [ ] **Inspect inventory** to confirm `assembled_plan` and `metric_mosaic` are available
- [ ] **Execute `resolve_door_positions`** (required to generate `door_positions`)
- [ ] **Verify `door_positions`** is in inventory
- [ ] **Publish** the final deliverable using the submission tool

## Cautions
- Requires `assembled_plan` and `metric_mosaic` in starting_stock
- No fallback for missing prerequisites
- `resolve_door_positions` must be executed exactly once
- Publication fails without complete `door_positions`

Current observations and environment feedback always override this skill.