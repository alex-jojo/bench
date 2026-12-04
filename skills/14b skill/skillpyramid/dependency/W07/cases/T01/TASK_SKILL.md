# Product-Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential manufacturing of product-nova with prerequisites, using pre-existing activated joint and treated core outputs.

## Possible Strategies
Follow the established sequence: shape_joint → assemble_unit → tune_unit → package_unit → finish_work_order, verifying outputs through inspection at each step.

## Retrieved Lessons
- **sequential-manufacturing-workflow-with-prerequisites**: Confirms need for ordered steps with dependencies.
- **dependency-w07-r07**: Validates the critical sequence (shape_joint, assemble_unit, tune_unit) for product-nova.
- **dependency-w07-r04**: Shows direct shaping is possible with pre-activated joint.
- **dependency-w07-r02**: Emphasizes verification via inspect before submission.

## Execution Checklist
1. **Inspect** to confirm starting_stock contains `output:activate_joint` and `output:treat_core`.
2. Run `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).
3. **Inspect** to verify `output:shape_joint` is available.
4. Run `assemble_unit` to produce `output:assemble_unit` (requires `output:shape_joint` and `output:treat_core`).
5. **Inspect** to verify `output:assemble_unit` is available.
6. Run `tune_unit` to produce `output:tune_unit` (requires `output:assemble_unit`).
7. **Inspect** to verify `output:tune_unit` is available.
8. Run `package_unit` to produce `output:package_unit` (requires `output:tune_unit`).
9. **Inspect** to confirm all required outputs (`output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.
10. Submit via `finish_work_order` when all prerequisites are met.

## Cautions
- Never repeat operations like `activate_joint` or `treat_core` as they are already present in starting_stock.
- Ensure `inspect` confirms each output before proceeding to avoid irreversible failure.
- Verify work_units consumption (each step costs 1 unit; 24 available is sufficient).
- Do not exceed remaining_calls (32 allowed; this sequence uses 5 calls: 4 processing + 1 submission).

Current observations and environment feedback always override this skill.