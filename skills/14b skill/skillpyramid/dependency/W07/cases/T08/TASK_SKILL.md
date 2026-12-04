# Product-Nova Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential manufacturing workflow for product-nova when starting stock includes treated core but requires missing assembly, tuning, and packaging outputs.

## Possible Strategies
1. Confirm availability of treated core via inspection
2. Execute joint activation and shaping as prerequisites for assembly
3. Run assembly, tuning, and packaging in sequence
4. Verify all required outputs through inspection
5. Submit via finish_work_order when acceptance criteria are met

## Retrieved Lessons
- **sequential-manufacturing-workflow-with-prerequisites**: Ordered steps with prerequisites are required to avoid irreversible failures. Operations like `shape_joint` require `activate_joint` first; `assemble_unit` depends on `form_core` and `treat_core`.
- **dependency-w07-r07**: Product-nova requires `activate_joint`, `shape_joint`, `assemble_unit`, and `tune_unit` in sequence. Starting stock with treated core means core-forming/treatment steps are already completed.
- **dependency-w07-r02**: Inspection is necessary to verify output availability before proceeding. Repeating operations would scrap the workpiece.

## Execution Checklist
1. **Inspect** to confirm `output:treat_core` is available in starting stock
2. **Run `activate_joint`** to produce `output:activate_joint` (prerequisite for shaping)
3. **Run `shape_joint`** to produce `output:shape_joint` (prerequisite for assembly)
4. **Run `assemble_unit`** to produce `output:assemble_unit` (requires treated core and shaped joint)
5. **Run `tune_unit`** to produce `output:tune_unit` (final tuning step for product-nova)
6. **Run `package_unit`** to produce `output:package_unit` (final packaging step)
7. **Inspect** to verify all required outputs (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present
8. **Submit via `finish_work_order`** when all acceptance criteria are satisfied

## Cautions
- Avoid repeating operations like `treat_core` or `form_core` as they would scrap the workpiece
- Ensure sufficient work units (24 available) for all required steps
- Confirm output dependencies through inspection before submission to avoid incomplete acceptance
- Do not skip prerequisite steps like `activate_joint` before `shape_joint` or `assemble_unit`

Current observations and environment feedback always override this skill.