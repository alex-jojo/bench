# Direct Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output (`output:form_core`) directly when no prior processing operations are required, using minimal calls and work units.

## Possible Strategies
1. Directly activate the `form_core` tool since the starting stock indicates no prior processing operations are needed.
2. Confirm the output is available via inspection.
3. Submit the completed output using the appropriate submission tool.

## Retrieved Lessons
- **dependency-w08-r02**: If the target output's prerequisite is present in `starting_stock`, directly activate the tool producing the target output. While this example doesn't explicitly mention `form_core` prerequisites, the absence of prior processing in `starting_stock` implies no additional steps are required.
- **dependency-w08-r06**: Resource management is critical; ensure sufficient work units (24 available) and calls (32 remaining) for the operation.

## Execution Checklist
1. **Verify Tool Availability**: Confirm `form_core` is in the current action_space.  
2. **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.  
3. **Inspect Output**: Use `inspect` to confirm `output:form_core` is available and the operation is recorded.  
4. **Submit Output**: Use `finish_work_order` to submit the completed target output, as it satisfies the local/product acceptance rule.  

## Cautions
- Assumes no hidden prerequisites for `form_core`; verify tool availability in current action_space.  
- If `form_core` fails (e.g., due to missing prerequisites), alternative steps like `treat_core` may be required, but this is not tested here.  
- Ensure sufficient work units (1 unit consumed by `form_core`) and calls (3 calls used: 1 for `form_core`, 1 for `inspect`, 1 for `finish_work_order`).  

Current observations and environment feedback always override this skill.