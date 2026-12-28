# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by sequentially calibrating the bench and executing the tune_unit tool, as no prior processing operations are required.

## Possible Strategies
1. **Calibrate the bench** to generate the calibrated_fixture output, which is a prerequisite for the tune_unit tool.  
2. **Run the tune_unit tool** to directly produce the required output.  
3. **Submit the final product** using the finish_work_order tool to complete the work order.

## Retrieved Lessons
- **product-processing-workflow**: Requires sequential tool usage (calibrate_bench → tune_unit) for product validation.  
- **dependency-w04-r07**: The tune_unit tool can be applied directly if the calibrated_fixture is available.  
- **dependency-w04-r09**: The workflow includes calibrate_bench as a necessary step for downstream operations.

## Execution Checklist
1. **Calibrate the bench** using the `calibrate_bench` tool to generate `output:calibrate_bench`.  
2. **Run the tune_unit** tool to produce `output:tune_unit`.  
3. **Submit the product** using the `finish_work_order` tool to end the work order.  

   - **Verify**: Ensure all required outputs (`output:tune_unit`) are present and meet acceptance criteria.  
   - **Check Resources**: Confirm sufficient work units (24) and remaining calls (32) are available.  

## Cautions
- **Prerequisite Check**: The `calibrate_bench` must be executed first to generate the calibrated_fixture, as it is a required input for the `tune_unit` tool.  
- **Irreversibility**: Once the `tune_unit` is executed, no further operations can be performed.  
- **Submission**: Use `finish_work_order` only when all outputs meet the target criteria.  
- **Environment Feedback**: Always override the skill with current observations and tool availability.  

Current observations and environment feedback always override this skill.