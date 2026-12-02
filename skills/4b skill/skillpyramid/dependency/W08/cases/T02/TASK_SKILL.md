# Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the formed core output directly when no prior processing operations are required, ensuring minimal calls and resource use.

## Possible Strategies
1. Execute the `form_core` tool to produce the required output.
2. Confirm output availability via inspection.
3. Submit the completed product using `finish_work_order`.

## Retrieved Lessons
- **sequential-processing-pattern**: Direct tool use when no prerequisites are listed.
- **sequential-assembly-process-for-product-manufacturing**: Submission workflow via `finish_work_order`.

## Execution Checklist
1. **Run form_core**: Execute the core-forming station to generate `output:form_core`.
2. **Inspect**: Verify `output:form_core` is available in `available_outputs`.
3. **Submit**: Use `finish_work_order` to end the work order once the required output is validated.

## Cautions
- No prior operations are needed; avoid unnecessary calls.
- Submission requires exact output match (`output:form_core` must be present).
- Inspect after processing to confirm output availability before submission.