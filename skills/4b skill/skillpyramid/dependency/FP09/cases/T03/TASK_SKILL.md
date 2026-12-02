# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and wall network.

## Possible Strategies
1. Confirm the availability of the assembled plan and wall network from the starting stock.
2. Execute the `build_floor_slabs` tool to produce the required output.
3. Validate the presence of `floor_slabs` in the inventory before submission.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Sequential processing of plan elements ensures valid outputs.
- **dependency-fp09-r02**: Room-based output generation requires validated wall and room data.
- **dependency-fp09-r16**: Plan-to-slab mapping is complete when key inputs are confirmed.

## Execution Checklist
1. **Inspect inventory**: Confirm `assembled_plan` and `wall_network` are available (already in starting_stock).
2. **Build floor slabs**: Call `build_floor_slabs` to generate the output.
3. **Validate output**: Ensure `floor_slabs` is confirmed in `available_outputs`.
4. **Submit deliverable**: Use `publish` to end the work order when all artifacts are validated.

## Cautions
- Ensure no prior processing of `floor_slabs` has occurred (they are not in starting_stock).
- Verify `assembled_plan` is fully integrated before construction.
- Do not repeat processing steps once completed, as it voids the candidate.
- Monitor work units to avoid exceeding the limit (12 available, 1 consumed by `build_floor_slabs`).

Current observations and environment feedback always override this skill.