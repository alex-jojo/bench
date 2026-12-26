# Tune-Station Output Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the tuning-station output (`output:tune_unit`) by executing the tuning station tool when all required prerequisites are satisfied.

## Possible Strategies
1. Verify that all required inputs for `tune_unit` are available in the starting stock.
2. Execute the `tune_unit` tool to produce the output.
3. Submit the completed product using `finish_work_order` to end the work order.

## Retrieved Lessons
- **dependency-w05-r17**: Confirm that all required outputs for `tune_unit` are present in the starting stock (e.g., `output:assemble_unit`, `output:form_core`, `output:shape_joint`, `output:activate_joint`).
- **dependency-w05-r14**: Ensure that no missing prerequisites exist before initiating the tuning station.
- **dependency-w05-r10**: Follow the correct processing sequence, as the tuning station depends on prior steps.

## Execution Checklist
1. **Check prerequisites**: Confirm that `output:assemble_unit`, `output:form_core`, `output:shape_joint`, and `output:activate_joint` are available (already present in starting stock).
2. **Execute `tune_unit`**: Run the tuning station tool to produce `output:tune_unit`.
3. **Submit product**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure no missing prerequisites before initiating the tuning station. Resource constraints may limit parallel processing.
- If the `tune_unit` tool fails, verify that all required outputs are present and that no hidden dependencies exist (e.g., unobserved resource constraints).
- Use `finish_work_order` only when the product meets the acceptance criteria.

Current observations and environment feedback always override this skill.