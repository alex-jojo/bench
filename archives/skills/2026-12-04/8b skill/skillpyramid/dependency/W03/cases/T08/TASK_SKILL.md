# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis by sequentially executing joint activation, shaping, assembly, tuning, and packaging operations using available tools while reusing the pre-existing treated core.

## Possible Strategies
1. Verify the treated core is available from starting stock
2. Execute joint activation to produce activated joint output
3. Shape the joint to generate shaped joint output
4. Assemble the unit using assembly-station output
5. Tune the unit to produce tuning-station output
6. Package the unit for final submission

## Retrieved Lessons
- **Joint Activation/Shape Requirement**: product-solis requires both `output:activate_joint` and `output:shape_joint` (from dependency-w03-r04)
- **Core Preparation**: treat_core is already present in starting stock, so form_core is not required (from dependency-w03-r18)
- **Direct Execution**: Use direct tool execution for atomic operations (from direct-tool-execution)

## Execution Checklist
1. **Verify Treated Core**: Confirm `treat_core` is available from starting stock
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`
4. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`
5. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`
6. **Package Unit**: Run `package_unit` to produce `output:package_unit`
7. **Submit Product**: Use `finish_work_order` when all required outputs are available

## Cautions
- Do not reprocess `treat_core` as it's already present in starting stock
- Monitor work unit consumption (24 units available)
- Ensure all required outputs are available before submission
- Avoid redundant operations that could scrap the workpiece
- Verify outputs via inspection after each processing step