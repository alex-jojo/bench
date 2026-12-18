# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` output directly when no prior processing has been performed on the stock, using the `form_core` tool.

## Possible Strategies
1. Verify sufficient work units (3 required for `form_core`) and remaining calls (minimum 1 for submission).
2. Execute `form_core` to generate `output:form_core` directly, as no prerequisites are listed in the starting stock.
3. Use `inspect` to confirm `output:form_core` is available in `available_outputs`.
4. Submit the completed output using `finish_work_order`.

## Retrieved Lessons
- **treat-core-formation**: Confirms core treatment (`treat_core`) is a separate step and not required for direct `form_core` production.
- **dependency-w05-r11**: Emphasizes that `form_core` can be a direct output when no prerequisites are needed, aligning with the task's starting stock condition.

## Execution Checklist
- **Verify Resources**: Ensure `work_units` ≥ 3 (for `form_core`) and `remaining_calls` ≥ 1 (for submission).  
- **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.  
- **Inspect Output**: Use `inspect` to confirm `output:form_core` is added to `available_outputs`.  
- **Submit Work Order**: Use `finish_work_order` to submit `output:form_core` as the target, since no further steps are required.  

## Cautions
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) before execution.  
- **No Prerequisites**: Assumes `form_core` does not require additional steps like `treat_core` or `calibrate_bench`, as stated in the starting stock.  
- **Single Use**: Repeating `form_core` or any step after completion will scrap the workpiece.  

Current observations and environment feedback always override this skill.