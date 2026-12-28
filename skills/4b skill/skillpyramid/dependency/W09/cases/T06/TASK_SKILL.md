# Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming operation to produce the required `output:form_core` when no prior processing steps are needed, as indicated by the starting stock status.

## Possible Strategies
Directly use the `form_core` tool to generate the target output, as no prerequisites are required according to the starting stock. Follow the core-forming workflow from the retrieved skills but skip unnecessary steps like core treatment or joint activation.

## Retrieved Lessons
- **Sequential Core-Processing Workflow**: Core formation (`form_core`) is a standalone step when no prior operations are required.
- **Product Processing Workflow**: Confirm that `form_core` is the minimal required step for this target when starting stock is empty.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior operations have been performed (as per task instruction).
2. **Execute form_core**: Run the core-forming station to produce `output:form_core`.
3. **Verify Output**: Ensure `output:form_core` is present in available_outputs.
4. **Submit via finish_work_order**: Use the specified submission tool to end the work order once the target output is achieved.

## Cautions
- Do not attempt to calibrate the bench or activate joints if they are not required by the task.
- Verify that `form_core` has sufficient work units (24 available) and calls (32 remaining) before execution.
- If `form_core` fails, no further steps can be taken as the workpiece is permanently scrapped.