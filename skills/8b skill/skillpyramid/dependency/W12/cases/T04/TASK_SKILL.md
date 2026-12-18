# Produce Shaped Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly using the joint-shaping tool when no prerequisites are observed in the starting stock.

## Possible Strategies
Apply the `shape_joint` tool directly to generate the required output, as no prior processing is needed and the tool is available in the action space.

## Retrieved Lessons
- **direct-tool-application**: Apply tools directly when inputs are available. 
- **dependency-w12-r12**: Shaped Joint Production via Treated Core (adapted for cases where `treated_core` is pre-existing or irrelevant). 

## Execution Checklist
1. **Verify Tool Availability**: Confirm `shape_joint` is listed in the current action space.  
2. **Execute Tool**: Run the `shape_joint` processing step to produce `output:shape_joint`.  
3. **Confirm Output**: Use `inspect` to verify `output:shape_joint` appears in `available_outputs`.  
4. **Submit Result**: Use `finish_work_order` to submit the completed output for acceptance.  

## Cautions
- Assumes no hidden prerequisites; verify tool availability in the current action space before execution.  
- If `treated_core` is required (per dependency-w12-r12) but not present, this skill may fail. Ensure `treated_core` is available if prerequisites exist.  
- Avoid unnecessary steps like `form_core` or `treat_core` unless explicitly required by other rules.  

Current observations and environment feedback always override this skill.