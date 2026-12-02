# Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the formed core output directly when no prior processing operations are required, ensuring compliance with the target acceptance criteria.

## Possible Strategies
- Directly execute the `form_core` tool to produce the required output, as no starting processing steps are listed.
- Verify the output via `inspect` before submission to confirm availability.
- Use `finish_work_order` for final submission once the target is achieved.

## Retrieved Lessons
- **product-creation-workflow**: Core processing is a foundational step in product creation, requiring direct execution of `form_core` when no prior steps are needed.
- **dependency-w01-r02**: The `form_core` tool must be executed when `treat_core` is in starting stock, though no prior processing is listed here. This confirms the direct applicability of `form_core` in this context.

## Execution Checklist
1. **Check Resources**: Ensure sufficient work units (24 available) and no resource constraints.
2. **Execute form_core**: Run the core-forming station to produce `output:form_core`.
3. **Inspect Output**: Use `inspect` to confirm `output:form_core` is available and meets acceptance criteria.
4. **Submit via finish_work_order**: Once `output:form_core` is validated, submit via `finish_work_order` to end the work order.

## Cautions
- **Missing Prerequisites**: If `form_core` requires unlisted inputs (e.g., `treat_core`), the workflow will fail. However, the starting stock includes no processing operations, so `form_core` is directly applicable.
- **Resource Constraints**: Ensure work units are sufficient for the operation. If work units are exhausted, the operation will fail.
- **Submission Validity**: Only use `finish_work_order` when all required outputs (`output:form_core`) are confirmed via `inspect`.
- **Single-Use Processing**: Repeating `form_core` after completion will scrap the workpiece. Avoid redundant operations.

Current observations and environment feedback always override this skill.