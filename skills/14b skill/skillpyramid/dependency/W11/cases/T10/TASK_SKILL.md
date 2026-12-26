# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery when starting stock contains preloaded treated core output, requiring minimal supplemental processing to meet delivery acceptance rules.

## Possible Strategies
1. Confirm preloaded treated core sufficiency via inspection
2. Execute minimal required supplemental processing steps in logical sequence
3. Validate all delivery prerequisites through inspection
4. Submit via deliver command when all requirements are met

## Retrieved Lessons
- From dependency-w11-r20: Direct submission is valid when target output is preloaded, but inspection is required to confirm availability
- From workflow-composition-for-output-production: Processing steps must be executed in dependency-validated sequence
- From dependency-w11-r10: Product delivery requires sequential processing of core treatment, joint shaping, fixture calibration, unit tuning, core forming, assembly, packaging, and delivery

## Execution Checklist
1. Use inspect to confirm treated core output is available in starting_stock
2. Execute shape_joint to produce shaped joint output (if not already present)
3. Execute calibrate_bench to produce calibrated fixture output (if not already present)
4. Execute tune_unit to produce tuning-station output (if not already present)
5. Execute assemble_unit to produce assembly-station output (if not already present)
6. Execute package_unit to produce packaging-station output (if not already present)
7. Use inspect to validate all required outputs are available
8. Use deliver command to submit the product for delivery acceptance

## Cautions
- Avoid redundant processing of preloaded treated core output
- Ensure all delivery prerequisites are fully met before submission
- Respect single-use processing constraints (repeating operations will scrap the workpiece)
- Monitor work unit consumption (24 available) and call limits (32 remaining)
- If inspection reveals missing prerequisites, adjust processing sequence accordingly

Current observations and environment feedback always override this skill.