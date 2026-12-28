# assemble_unit_direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the assembly-station output (`output:assemble_unit`) directly by executing the `assemble_unit` tool, as no prior processing operations are required according to the starting stock.

## Possible Strategies
Execute the `assemble_unit` tool to produce the required output, then submit via `finish_work_order` since the target is met.

## Retrieved Lessons
- **product-assembly-process**: Confirms that `assemble_unit` is a standalone tool that directly produces the required output when no prerequisites are needed.
- **dependency-w06-r18**: Validates that `assemble_unit` can be executed independently if its prerequisites (e.g., `form_core`) are not explicitly listed in the starting stock.

## Execution Checklist
1. **Check starting stock**: Confirm no prior processing operations have been performed (`starting_stock`: "No listed processing operation has been performed").
2. **Run assemble_unit**: Execute the `assemble_unit` tool to generate `output:assemble_unit`.
3. **Submit via finish_work_order**: Use `finish_work_order` to submit the completed output, as the target is met.

## Cautions
- **No prerequisites**: The skill assumes no prior operations are required, as stated in the starting stock.
- **Submission validity**: Ensure `output:assemble_unit` is present in `available_outputs` before submission.
- **Resource constraints**: Monitor work units and remaining calls to avoid exceeding limits.