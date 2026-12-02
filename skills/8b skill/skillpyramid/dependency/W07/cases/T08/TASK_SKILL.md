# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-nova by sequentially executing joint shaping, activation, assembly, and tuning operations using the pre-existing treated core from starting_stock.

## Possible Strategies
1. Leverage the pre-existing treated core (from starting_stock) to bypass form_core processing
2. Execute joint shaping and activation to prepare components
3. Assemble unit using formed core and shaped joint
4. Tune assembled unit for quality compliance
5. Submit final product via designated submission tool

## Retrieved Lessons
- **Core Preparation**: Directly use existing treated_core from starting_stock (no need for form_core)
- **Joint Processing**: Shape_joint and activate_joint must precede assemble_unit
- **Final Tuning**: tune_unit is required before submission to ensure compliance
- **Submission**: Use finish_work_order for product acceptance, requiring all intermediate outputs

## Execution Checklist
1. **Confirm Treated Core Availability**: Verify treat_core is in available_outputs (already confirmed in starting_stock)
2. **Shape Joint**: Run shape_joint to produce shaped_joint output
3. **Activate Joint**: Run activate_joint to produce activated_joint output
4. **Assemble Unit**: Run assemble_unit with shaped_joint and formed_core (implicitly available)
5. **Tune Unit**: Run tune_unit to finalize product compliance
6. **Final Submission**: Use finish_work_order to submit product-nova when all required outputs are available

## Cautions
- Ensure all prerequisite outputs exist before tool execution
- Monitor remaining work units (24 available)
- Verify inspection reports before final submission
- Avoid redundant operations (e.g., calibrate_bench or package_unit not required for this workflow)
- Do not repeat completed operations to prevent workpiece scrap

Current observations and environment feedback always override this skill.