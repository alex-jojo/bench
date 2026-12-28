# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output by executing the core-forming process when no prior operations are required on the supplied stock.

## Possible Strategies
Directly apply the form_core tool since no processing operations have been performed on the supplied stock. This bypasses sequential dependencies outlined in the product manufacturing workflow when prerequisites are absent.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Core-forming is a foundational step in sequential manufacturing, but it can be executed independently when prerequisites are unmet.
- **dependency-w08-r02**: The formed core output is produced directly via form_core when the treated core (output:treat_core) is pre-supplied, though this case requires no prior processing.

## Execution Checklist
1. **Check Resources**: Confirm sufficient work units (current: 24) are available for processing.
2. **Run form_core**: Execute the core-forming station to produce the required output:output:form_core.
3. **Submit via finish_work_order**: Once the formed core output is generated, submit the product for acceptance using the specified submission tool.

## Cautions
- **No Prerequisites**: This skill assumes no prior processing operations have been performed on the supplied stock. Skipping form_core will prevent meeting the required_output.
- **Single-Use Processing**: Repeating form_core after it has been completed will scrap the workpiece. Ensure the operation is executed only once.
- **Resource Management**: Monitor work units to avoid exceeding limits during multi-step processes, though this skill focuses on a single operation.