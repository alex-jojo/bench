# Activated Joint Production Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-output manufacturing of the activated joint (output:activate_joint) using pre-existing treated core and calibrated fixture outputs

## Possible Strategies
Directly execute the activate_joint tool since required prerequisites (treated core and calibrated fixture) are already present in starting_stock, as confirmed by dependency-w04-r03 and product-assembly-workflow

## Retrieved Lessons
- dependency-w04-r03: Confirmed that activate_joint can be executed directly when required inputs (treated core, calibrated fixture) are available
- product-assembly-workflow: Confirms that core/joint processing sequences can be simplified when starting_stock already contains required components
- dependency-w04-r01: Validates that treated core is already present and available for use

## Execution Checklist
1. Verify starting_stock contains output:treat_core and output:calibrate_bench (confirmed in initial observation)
2. Execute activate_joint tool (requires no additional inputs beyond available starting_stock)
3. Confirm output:activate_joint appears in available_outputs via inspection
4. Submit using finish_work_order when target is met

## Cautions
- Do not repeat activate_joint or other processing steps - this would scrap the workpiece
- Ensure work_units ≥ 1 before executing activate_joint (current value: 24)
- Do not attempt to reorder operations - activate_joint must be executed before submission

Current observations and environment feedback always override this skill.