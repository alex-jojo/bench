# Assemble Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output by directly executing the assembly tool when no prior processing steps are required.

## Possible Strategies
Execute the `assemble_unit` tool to generate the required output, then submit the completed product using the designated submission tool.

## Retrieved Lessons
- **product-delivery-process**: Sequential execution pattern for direct tool use when no prerequisites exist.
- **sequential-processing-workflow**: Direct tool execution for target output when starting stock is unprocessed.

## Execution Checklist
1. **Run the assembly tool**: Execute `assemble_unit` to produce `output:assemble_unit`.
2. **Submit the product**: Use `finish_work_order` to submit the completed product after the output is generated.

## Cautions
- No prior processing steps are needed; direct execution of `assemble_unit` is sufficient.
- Ensure the submission tool (`finish_work_order`) is used only after the output is successfully generated.
- Verify that the output is present in `available_outputs` before submission.