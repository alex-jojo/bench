# Form Core Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the required formed core output by directly executing the form_core tool when no prior processing steps are indicated in the starting stock.

## Possible Strategies
Execute the form_core tool to generate the required output:form_core. Since no prior processing steps are indicated in the starting stock, this is the direct and necessary action.

## Retrieved Lessons
- **sequential-core-processing-schema**: Core-forming sequence is direct and standalone when no prerequisites are present.
- **dependency-w06-r02**: form_core is explicitly required to generate the target output when treat_core is available, but in this case, starting stock has no prior operations.

## Execution Checklist
1. **Run form_core**: Execute the core-forming station to produce the required output:form_core. No prerequisites are needed as starting stock contains no prior processing operations.
2. **Submit via finish_work_order**: Once output:form_core is successfully generated, submit the product for acceptance using the specified submission tool.

## Cautions
- Avoid unnecessary tool executions. Only run form_core as it is the direct path to the required output.
- Ensure submission occurs after successful core formation to complete the work order.
- If form_core fails due to missing prerequisites (e.g., treat_core), the workpiece is scrapped. However, the task explicitly requires only form_core, so no other steps are needed.