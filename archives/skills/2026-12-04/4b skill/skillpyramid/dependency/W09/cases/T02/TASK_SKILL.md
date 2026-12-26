# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized framework for assembling product-luma through sequential processing of core, joint, and calibration steps, culminating in packaging and delivery.

## Possible Strategies
Follow the structured sequential processing chain defined by product-assembly-pattern and structured-sequential-product-assembly, ensuring all prerequisite outputs are available before proceeding to the next step.

## Retrieved Lessons
- **product-assembly-pattern**: Sequential processing chain for core, joint, and calibration steps.
- **structured-sequential-product-assembly**: Step-ordering for core formation, joint shaping, calibration, assembly, tuning, and packaging.
- **dependency-w09-r08**: Resource management (work unit tracking, call counts).

## Execution Checklist
1. **form_core** - Run the core-forming station to produce its formed core output.  
2. **treat_core** - Run the core-treatment station to produce its treated core output.  
3. **activate_joint** - Run the joint-activation station to produce its activated joint output.  
4. **shape_joint** - Run the joint-shaping station to produce its shaped joint output.  
5. **calibrate_bench** - Run fixture calibration to produce its calibrated fixture output.  
6. **assemble_unit** - Run the assembly station to produce its assembly-station output.  
7. **tune_unit** - Run the tuning station to produce its tuning-station output.  
8. **package_unit** - Run the packaging station to produce its packaging-station output.  
9. **finish_work_order** - Submit the stated local or product target for acceptance and end the work order.

## Cautions
- Ensure all prerequisite outputs (e.g., formed core, treated core, activated joint) are available before proceeding.  
- Avoid redundant operations (e.g., re-running completed steps).  
- Monitor work unit consumption and remaining calls to avoid exceeding limits.  
- Reorder independent operations (e.g., calibrate_bench) legally if dependencies are met.  
- Verify that all required outputs (`product-luma`) are present in `available_outputs` before submission.  
- Use `inspect` to confirm outputs and operations after critical steps if environment feedback is ambiguous.  

Current observations and environment feedback always override this skill.