# Floor Slab Construction from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms directly from an existing assembled plan, leveraging pre-processed spatial data to avoid redundant geometry resolution.

## Possible Strategies
1. Confirm `assembled_plan` is available in starting_stock
2. Execute `build_floor_slabs` operation using `assembled_plan` as input
3. Validate output presence before submission

## Retrieved Lessons
- **dependency-fp05-r18**: Reuse `assembled_plan` instead of constructing wall networks when possible
- **dependency-fp05-r02**: Prioritize direct floor slab generation when `assembled_plan` contains room boundaries
- **dependency-fp05-r07**: Validate that `assembled_plan` contains necessary room boundaries for slab construction

## Execution Checklist
- **Confirm inventory**: Use `inspect` to verify `assembled_plan` is in available_outputs
- **Build floor slabs**: Execute `build_floor_slabs` (no additional inputs required for this tool)
- **Verify output**: Confirm `floor_slabs` appears in available_outputs
- **Submit deliverable**: Use `publish` when `floor_slabs` is confirmed in inventory

## Cautions
- Assumes `assembled_plan` contains complete room boundaries; may fail if plan is incomplete
- Does not include wall network construction steps (already handled in `assembled_plan` creation)
- Requires `assembled_plan` to be present in starting_stock; will fail if missing
- Cannot reuse `build_floor_slabs` after completion due to single-use constraint

Current observations and environment feedback always override this skill.