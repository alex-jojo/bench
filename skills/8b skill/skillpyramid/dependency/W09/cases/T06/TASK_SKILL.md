# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the `output:form_core` required by the work order.

## Possible Strategies
1. Directly run the `form_core` tool since the target output is available as a standalone process without dependent prerequisites.
2. Verify starting stock has no prior processing via inspection.
3. Execute the `form_core` operation using available work units.
4. Confirm output availability and submit via `finish_work_order`.

## Retrieved Lessons
- **treat-core-operation**: Confirms core treatment (`treat_core`) is a separate process from core formation (`form_core`). 
- **dependency-w09-r13**: Emphasizes that `form_core` can be a standalone requirement without needing `treat_core` unless explicitly specified. 
- **dependency-w09-r03**: Demonstrates the pattern of inspecting initial state, applying the target-specific tool, verifying output, and submitting via `finish_work_order`.

## Execution Checklist
1. **Inspect initial state**: Confirm no prior operations via `inspect` (starting_stock shows no processing).  
2. **Run core-forming operation**: Execute `form_core` to produce `output:form_core`.  
3. **Verify output availability**: Use `inspect` to confirm `output:form_core` is in `available_outputs` and operation is recorded.  
4. **Submit for completion**: Use `finish_work_order` to finalize the task, ensuring work units (24) and remaining calls (32) are sufficient.  

## Cautions
- Assumes no hidden dependencies; explicitly verify starting_stock has no prior processing.  
- Single-use constraint: Repeating `form_core` after success scraps the workpiece.  
- Ensure sufficient work units (24 available) for the operation and submission.  
- Use `finish_work_order` for submission, as `deliver` is reserved for product orders requiring multiple outputs.  

Current observations and environment feedback always override this skill.