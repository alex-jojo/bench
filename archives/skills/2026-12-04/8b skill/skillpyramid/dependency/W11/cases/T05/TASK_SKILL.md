# Assemble, Tune, Package, and Deliver Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-formed core and activated joint components from starting stock.

## Possible Strategies
1. Assemble the unit using pre-existing formed core and shaped joint (no additional processing needed)
2. Tune the assembled unit to meet quality requirements
3. Package the tuned unit for delivery
4. Submit the packaged product for delivery acceptance

## Retrieved Lessons
- **Avoid redundant processing** (dependency-w11-r20): Starting stock already contains treated_core, formed_core, shaped_joint, and activated_joint. Do not reprocess these outputs.
- **Assembly dependency** (dependency-w11-r13): assemble_unit requires form_core and treat_core (both present in starting stock)
- **Joint dependency** (dependency-w11-r12): shaped_joint requires activate_joint (already present)
- **Sequential processing** (dependency-w11-r08): Delivery requires all intermediate outputs (assemble_unit → tune_unit → package_unit)

## Execution Checklist
1. **Verify starting stock**: Confirm treated_core, formed_core, shaped_joint, and activated_joint are available (already present)
2. **Assemble unit**: Run `assemble_unit` (requires form_core and treat_core from starting stock)
3. **Tune unit**: Run `tune_unit` (requires assembled_unit output)
4. **Package unit**: Run `package_unit` (requires tuned_unit output)
5. **Deliver product**: Use `deliver` tool with packaged unit and all required outputs

## Cautions
- Do not reprocess pre-existing outputs (e.g., shape_joint or activate_joint)
- Ensure all required outputs are available before submission
- Use `inspect` to verify available_outputs before each processing step
- Avoid redundant calls to completed tools

Current observations and environment feedback always override this skill.