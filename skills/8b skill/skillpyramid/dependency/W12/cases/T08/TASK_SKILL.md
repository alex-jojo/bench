# Product Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion using pre-existing core and joint components through sequential tool application.

## Possible Strategies
1. Confirm pre-existing components (treated core, formed core, activated joint, shaped joint)
2. Execute assemble_unit to combine formed core and shaped joint
3. Run tune_unit on the assembled unit
4. Submit completed product-orion via finish_work_order

## Retrieved Lessons
- **dependency-w12-r07**: Requires tune_unit, form_core, treat_core, and assemble_unit for product-orion acceptance
- **direct-tool-application**: Directly apply tools when required inputs are available
- **dependency-w12-r02**: Use finish_work_order for local orders with single output targets

## Execution Checklist
1. **Verify Starting Stock**: Confirm treated_core, formed_core, activated_joint, shaped_joint are present
2. **Assemble Unit**: 
   - Execute `assemble_unit` (requires formed_core and shaped_joint)
   - Confirm `output:assemble_unit` in available_outputs
3. **Tune Unit**: 
   - Execute `tune_unit` (requires assembled unit)
   - Confirm `output:tune_unit` in available_outputs
4. **Submit Product**: 
   - Use `finish_work_order` for product-orion acceptance
   - Ensure all required outputs are present before submission

## Cautions
- Do not re-process form_core/treat_core as they are already in starting_stock
- Monitor work_units (24 available, 20 consumed in reference trajectory)
- Use `finish_work_order` instead of `deliver` for product-orion submission
- Verify all required outputs are present before final submission