# Tune-Station Output Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the tuning-station output ("output:tune_unit") by executing the tune_unit tool when all required inputs are available in the starting stock.

## Possible Strategies
1. Verify that the starting stock contains the required inputs (treated_core and formed_core).  
2. Execute the tune_unit tool to produce the output.  
3. Submit the completed product via the finish_work_order tool.  

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Confirms that tune_unit is part of a validated sequence requiring pre-supplied outputs.  
- **dependency-w10-r08**: Validates that starting_stock inputs (treated_core, formed_core) are sufficient for tune_unit execution.  

## Execution Checklist
- **Check available outputs**: Ensure "output:treated_core" and "output:formed_core" are present (confirmed via starting_stock).  
- **Run tune_unit**: Execute the tool to generate "output:tune_unit".  
- **Submit via finish_work_order**: Use the submission tool to end the work order after successful processing.  

## Cautions
- Ensure no missing prerequisites exist before executing tune_unit; otherwise, the workpiece is scrapped.  
- Verify that the submission tool ("finish_work_order") is valid when all required outputs are present.  
- Avoid redundant steps (e.g., reprocessing treated_core or formed_core) since they are already in the starting stock.  

Current observations and environment feedback always override this skill.