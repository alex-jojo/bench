# Assembly-Station Output Production Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing `output:assemble_unit` when no prior processing has been performed on the workpiece.

## Possible Strategies
1. Directly execute the `assemble_unit` operation to produce the required output, as no prerequisites are listed in the starting stock.
2. Validate output availability through inspection before submission.

## Retrieved Lessons
- **workflow-composition-for-output-production**: Provides a structured approach to validate prerequisites and ensure compliance with acceptance rules.
- **dependency-w11-r05**: Demonstrates that `form_core` may be a prerequisite for `assemble_unit` in some configurations.
- **dependency-w11-r20**: Shows that direct submission is valid when the target output is ready, avoiding redundant processing.

## Execution Checklist
1. **Inspect** the workpiece to confirm no prior outputs exist (as per `starting_stock`).
2. **Execute** the `assemble_unit` operation to produce the required output.
3. **Reinspect** to confirm `output:assemble_unit` is available in `available_outputs`.
4. **Submit** via `finish_work_order` to complete the work order.

## Cautions
- Ensure no hidden prerequisites (e.g., `form_core`) are required in this specific configuration, as inferred from `dependency-w11-r05`.
- Avoid redundant operations that consume work units or risk scrapping the workpiece.
- Always validate output availability through inspection before submission to prevent errors.

Current observations and environment feedback always override this skill.