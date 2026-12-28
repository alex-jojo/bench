# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the form_core tool to generate the required output:form_core when no prior operations have been performed on the supplied stock.

## Possible Strategies
Directly execute the form_core tool since no prior operations are needed per starting_stock. No intermediate steps (e.g., treat_core) are required as the starting_stock explicitly states no processing has been performed.

## Retrieved Lessons
- **product-processing-workflow**: Confirms that form_core is a standalone step when no prerequisites are present.
- **dependency-w04-r06**: Validates that form_core is required when treated_core is available in the starting stock, which is explicitly stated here.

## Execution Checklist
1. **Run form_core**  
   - Execute the core-forming station to produce its formed core output.  
   - This step is required as no prior operations have been performed on the supplied stock.  

2. **Submit finished product**  
   - Use the finish_work_order tool to submit the completed product for acceptance.  
   - This is valid once output:form_core is generated, as the work order’s target is explicitly met.

## Cautions
- Starting_stock indicates no prior operations, so prerequisite checks are skipped.  
- Failure to execute form_core will result in workpiece scrapping.  
- Ensure work_units are available (24 initially) to complete the step.  
- No other tools (e.g., treat_core, calibrate_bench) are needed for this target.  

Current observations and environment feedback always override this skill.