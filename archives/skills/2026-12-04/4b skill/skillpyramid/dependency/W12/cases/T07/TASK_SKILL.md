# Calibrate Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the calibrate_bench tool to produce the required calibrated fixture output when the activated joint is available in the starting stock.

## Possible Strategies
- Directly run the calibrate_bench tool to generate the calibrated fixture output, as no additional prerequisites are needed beyond the provided activated joint.

## Retrieved Lessons
- **product-delivery-process**: Sequential execution pattern for tool-based product delivery.
- **sequential-processing-workflow**: Step-by-step processing logic to ensure all required outputs are met.

## Execution Checklist
1. **Run calibrate_bench tool** to produce the calibrated fixture output (`output:calibrate_bench`).  
2. **Submit the finished product** using `finish_work_order` after the output is generated.  

   - Ensure the `calibrate_bench` tool is selected from the available action space.  
   - Verify the output is present in `available_outputs` before submission.  

## Cautions
- **Missing prerequisites**: If the activated joint is not available, the workpiece is permanently scrapped.  
- **Tool-specific constraints**: The `calibrate_bench` tool does not require additional inputs beyond the starting stock.  
- **Submission timing**: Submit only after the `calibrate_bench` output is confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.