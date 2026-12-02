# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` deliverable by first activating the joint and then shaping it, following prerequisite dependency rules.

## Possible Strategies
1. Verify starting stock has no prior processing
2. Activate joint to create `output:activate_joint` using `activate_joint` tool
3. Shape joint using `shape_joint` tool with `output:activate_joint` as input
4. Confirm output availability via inspection
5. Submit final output using `finish_work_order`

## Retrieved Lessons
- **dependency-w11-r04**: Requires explicit validation of `output:activate_joint` before executing `shape_joint`
- **dependency-w11-r03**: Direct activation is valid when no prerequisites exist in starting stock
- **dependency-w11-r13**: Processing sequence enforcement through prerequisite validation

## Execution Checklist
1. **Inspect starting stock**: Confirm no prior processing via `inspect` tool
2. **Run activate_joint**: Execute `activate_joint` to produce `output:activate_joint` (cost: 1 work unit)
3. **Run shape_joint**: Use `shape_joint` with `output:activate_joint` as input (cost: 1 work unit)
4. **Inspect available_outputs**: Verify `output:shape_joint` is present via `inspect` tool
5. **Submit output**: Use `finish_work_order` to complete the work order

## Cautions
- **Prerequisite validation**: Always confirm `output:activate_joint` exists before attempting `shape_joint`
- **Work unit management**: Reserve sufficient work units (24 available, 2 required for this sequence)
- **Starting stock verification**: Ensure no prior processing exists as stated in task parameters
- **Submission requirement**: Final submission via `finish_work_order` is mandatory for acceptance

Current observations and environment feedback always override this skill.