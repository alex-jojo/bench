# Floor-Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required tools, ensuring compliance with resource constraints and submission rules.

## Possible Strategies
1. Confirm the availability of `assembled_plan` from starting stock.
2. Execute `build_floor_slabs` to produce `floor_slabs`.
3. Verify `floor_slabs` are in the confirmed inventory.
4. Call `publish` to submit the deliverable.

## Retrieved Lessons
- **floor-plan-model-construction-sequence**: Sequential processing of wall networks, openings, and room boundaries is critical for final slab generation.
- **dependency-fp06-r14**: Resource management requires strict adherence to work unit and call limits.

## Execution Checklist
1. **Confirm Input Availability**: Ensure `assembled_plan` is in `available_outputs` (from starting stock).
2. **Execute Build Floor Slabs**: Call `build_floor_slabs` to generate `floor_slabs` (costs 1 work unit, 1 call).
3. **Verify Output**: Check `floor_slabs` are confirmed in `available_outputs`.
4. **Submit Deliverable**: Call `publish` only after all required artifacts (`floor_slabs`) are validated.

## Cautions
- **No Repeats**: Do not reuse `build_floor_slabs` if `floor_slabs` already exist in the inventory.
- **Resource Limits**: Monitor work units (start: 12 → end: 11 after this step) and remaining calls (start: 14 → end: 13).
- **Dependency Chain**: Ensure `assembled_plan` is fully available before initiating slab generation.
- **Submission Rules**: `publish` is irreversible and requires all artifacts to be confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.