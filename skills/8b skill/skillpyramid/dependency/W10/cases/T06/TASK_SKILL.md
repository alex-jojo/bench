# Direct Core Formation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` by directly executing the core-forming tool when no prerequisites are needed in starting_stock.

## Possible Strategies
1. Confirm starting_stock has no prior processing operations
2. Execute the `form_core` tool directly
3. Verify `output:form_core` is available in available_outputs
4. Submit the completed output using `finish_work_order`

## Retrieved Lessons
- **execute-tool-directly**: Executes tools when prerequisites are met in starting_stock, forming the basis for task-specific workflows.
- **dependency-w10-r03**: Valid when target output is producible by a single tool with no intermediate steps.

## Execution Checklist
1. **Verify starting_stock**: Confirm "No listed processing operation has been performed" in starting_stock
2. **Execute tool**: Run `form_core` to produce `output:form_core`
3. **Inspect outputs**: Use `inspect` to confirm `output:form_core` appears in available_outputs
4. **Submit result**: Use `finish_work_order` to submit the completed product

## Cautions
- Assumes `form_core` requires no additional inputs beyond starting_stock
- Verify starting_stock explicitly before execution
- Ensure remaining_work_units (24) and remaining_calls (32) are sufficient for execution

Current observations and environment feedback always override this skill.