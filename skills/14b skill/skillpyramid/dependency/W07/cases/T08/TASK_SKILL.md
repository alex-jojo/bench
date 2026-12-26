# Product-Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product assembly for product-nova qualification when treated core is preloaded but other processing steps are missing

## Possible Strategies
Verify current state, perform missing sequential processing steps required for product-nova qualification, and submit via finish_work_order when all criteria are met

## Retrieved Lessons
- **dependency-w07-r07**: Product-nova requires form_core, treat_core, activate_joint, shape_joint, assemble_unit, and tune_unit outputs. Treat_core is already present in starting_stock.
- **sequential-product-assembly-delivery**: Processing steps must be ordered with dependencies respected (e.g., shape_joint must precede activate_joint).
- **dependency-w07-r01**: Direct treatment of core is sufficient for treat_core output when starting stock is unprocessed, but form_core is required for product-nova even if treat_core exists.

## Execution Checklist
1. **Inspect** to verify available outputs and remaining resources
2. If **form_core** is missing, execute `form_core` (costs 1 work unit)
3. Execute `shape_joint` (independent step, costs 1 work unit)
4. Execute `activate_joint` (requires completed shape_joint, costs 1 work unit)
5. Execute `assemble_unit` (independent step, costs 1 work unit)
6. Execute `tune_unit` (independent step, costs 1 work unit)
7. **Inspect** again to confirm all required outputs are present
8. Submit via `finish_work_order` when all product-nova acceptance rules are satisfied

## Cautions
- Must avoid repeating completed operations which would scrap the workpiece
- Work unit constraints require efficient ordering of operations (total 5 units needed for missing steps)
- Must verify all product-nova acceptance rules before submission (form_core, treat_core, activate_joint, shape_joint, assemble_unit, tune_unit)
- Cannot assume availability of outputs not in starting_stock (e.g., form_core must be generated explicitly)
- Independent operations (assemble_unit/tune_unit) can be reordered but dependencies (shape_joint → activate_joint) must be respected

Current observations and environment feedback always override this skill.