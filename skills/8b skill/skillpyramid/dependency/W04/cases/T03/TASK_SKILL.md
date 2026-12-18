# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing is required, then verify and submit.

## Possible Strategies
Execute the core-forming operation directly since no prior processing is needed, then verify and submit.

## Retrieved Lessons
- **dependency-w04-r02**: Confirms direct formation is viable if treated_core is in starting_stock, but this case assumes form_core can be executed without prerequisites.
- **product-assembly-workflow**: Emphasizes sequential processing with verification, but this task requires only the final output.

## Execution Checklist
1. **Run form_core**: Use the core-forming station to produce `output:form_core`.  
2. **Inspect**: Verify `output:form_core` is available in `available_outputs`.  
3. **Submit**: Use `finish_work_order` to complete the work order once the target output is confirmed.

## Cautions
- Assumes `form_core` does not require additional inputs. Verify inspection confirms output before submission.  
- If `form_core` fails, check resource constraints (work units/calls) and retry.  
- Ensure no conflicting prerequisites are missing, as starting_stock indicates no prior processing.