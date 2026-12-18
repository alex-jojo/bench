# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging pre-existing treated core, activated joint, and formed core components through sequential processing.

## Possible Strategies
1. Confirm availability of pre-existing components: treated_core, activated_joint, formed_core
2. Execute shape_joint processing using activated_joint
3. Assemble_unit using form_core, treat_core, activate_joint, and shape_joint outputs
4. Tune_unit with assembled unit
5. Package_unit with tuned unit
6. Submit final product via deliver tool

## Retrieved Lessons
- **Core and joint preparation** (dependency-w03-r05): Requires treat_core → form_core sequence, but starting stock provides both outputs directly
- **Sequential processing** (dependency-w03-r08): Validates activate_joint → shape_joint → assemble_unit → tune_unit → package_unit → deliver workflow
- **Direct core formation** (dependency-w03-r02): Confirms form_core can be used directly when treated_core is present in stock

## Execution Checklist
1. **Verify starting stock**: Confirm treated_core, activated_joint, and formed_core are available
2. **Run shape_joint**: Requires activated_joint (already present)
3. **Run assemble_unit**: Requires form_core (present), treat_core (present), activate_joint (present), shape_joint (new output)
4. **Run tune_unit**: Requires assemble_unit output
5. **Run package_unit**: Requires tune_unit output
6. **Submit via deliver**: Requires all previous outputs for delivery acceptance

## Cautions
- Ensure all processing steps are executed in correct order to avoid missing prerequisites
- Monitor remaining work units (24 available for 4 processing steps)
- Verify deliver tool is used for submission, not finish_work_order
- Do not repeat completed operations or attempt processing with missing prerequisites
Current observations and environment feedback always override this skill.