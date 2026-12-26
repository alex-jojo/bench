# Form Core Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming tool directly to produce the required `output:form_core` when no prerequisite processing steps are indicated in the starting stock.

## Possible Strategies
- Directly apply the `form_core` tool since no prior operations are listed in the starting stock.
- Submit the completed product using `finish_work_order` after successful processing.

## Retrieved Lessons
- **product-delivery-process**: Validate that the core-forming step is part of a sequential workflow, though no intermediate steps are required here.
- **sequential-processing-workflow**: Apply tools in the specified order, even if no prerequisites are needed.

## Execution Checklist
1. **Check starting stock**: Confirm no prior processing operations are listed (as per the task context).
2. **Execute `form_core`**: Run the core-forming tool to produce `output:form_core`.
3. **Verify output**: Ensure `output:form_core` is generated and available.
4. **Submit via `finish_work_order`**: Use the specified submission tool to end the work order after meeting the target.

## Cautions
- No missing prerequisites are indicated in the starting stock, so no irreversible failure risks.
- Ensure sufficient work units (24 available) are present before executing `form_core`.
- Do not reorder independent operations unless explicitly allowed by the rules.