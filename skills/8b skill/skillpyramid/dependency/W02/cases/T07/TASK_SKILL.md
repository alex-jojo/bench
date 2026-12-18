# Product Nova Assembly and Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps and submitting via the deliver tool.

## Possible Strategies
1. Confirm starting_stock contains: treat_core, shape_joint, form_core, activate_joint
2. Execute missing processing steps: calibrate_bench → assemble_unit → tune_unit
3. Inspect to verify all required outputs are available
4. Submit for delivery using the deliver tool

## Retrieved Lessons
- **dependency-w02-r09**: Product-Nova requires sequential processing of activate_joint → calibrate_bench → form_core → shape_joint → assemble_unit → tune_unit
- **dependency-w02-r19**: Product-Nova acceptance requires all core processing outputs (treat_core, form_core, shape_joint, calibrate_bench, assemble_unit)
- **dependency-w02-r18**: Core preparation (treat_core, form_core) and joint activation (activate_joint) are prerequisites
- **dependency-w02-r04**: Direct shaping from activated joint is valid when activate_joint is present

## Execution Checklist
1. **Verify starting_stock**: Confirm treat_core, shape_joint, form_core, activate_joint are present
2. **Run calibrate_bench**: Requires no inputs (already in starting_stock)
3. **Run assemble_unit**: Requires calibrate_bench output
4. **Run tune_unit**: Requires assemble_unit output
5. **Inspect**: Confirm available_outputs includes treat_core, shape_joint, form_core, activate_joint, calibrate_bench, assemble_unit
6. **Deliver**: Submit via deliver tool when all required outputs are available

## Cautions
- Do not skip inspection steps; missing outputs invalidate delivery
- Avoid repeating completed operations (e.g., treat_core, form_core)
- Monitor work_units (3 steps × 1 unit = 3 units consumed)
- Use deliver tool only when all required outputs are present
Current observations and environment feedback always override this skill.