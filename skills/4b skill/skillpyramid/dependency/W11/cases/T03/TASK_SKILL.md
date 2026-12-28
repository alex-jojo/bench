# Assemble-Unit Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the assembly-station output by directly running the assemble_unit tool when no prior processing operations are required.

## Possible Strategies
Run the assemble_unit tool to generate the required output, as no prerequisites are indicated in the starting stock. Follow the sequential processing rules from the delivery pipeline skill when applicable.

## Retrieved Lessons
- Use the assemble_unit tool when directly producing the assembly-station output.
- Follow sequential processing rules from the delivery pipeline skill when applicable.
- Ensure the required output is present in available_outputs before submission.

## Execution Checklist
1. Confirm no prior processing operations are required (starting stock indicates none).
2. Execute the `assemble_unit` tool to produce `output:assemble_unit`.
3. Verify `output:assemble_unit` is present in available_outputs.
4. Submit via `finish_work_order` to end the work order.

## Cautions
- Ensure the `assemble_unit` tool is available in the action space.
- No missing prerequisites exist in the starting stock.
- Do not repeat completed operations (single-use processing constraint).
- Always verify output availability before submission.