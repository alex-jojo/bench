# Product Nova Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce a qualified product-nova by assembling, tuning, and packaging components using pre-supplied treated core, activated joint, and formed core, following the required processing sequence and acceptance rules.

## Possible Strategies
1. **Sequence Validation**: Confirm that the required outputs (`activate_joint`, `assemble_unit`, `shape_joint`, `tune_unit`) are available or can be generated from starting stock.
2. **Tool Execution**: Use `assemble_unit`, `tune_unit`, and `package_unit` to complete the product-nova workflow.
3. **Submission**: Finalize the product via `finish_work_order` once all required outputs are validated.

## Retrieved Lessons
- **Sequential Processing**: Follow the order `activate_joint → shape_joint → assemble_unit → tune_unit → package_unit` to ensure dependencies are met.
- **Acceptance Rules**: Product-nova requires `assemble_unit`, `tune_unit`, and `package_unit` outputs.
- **Resource Management**: Use available work units (24) and avoid redundant steps to minimize calls.

## Execution Checklist
1. **Check Starting Stock**: Confirm `treated_core`, `activated_joint`, and `formed_core` are available.
2. **Execute Shape Joint**: Run `shape_joint` to generate shaped joint output (required for product-nova).
3. **Assemble Unit**: Use `assemble_unit` to combine core and joint into the unit.
4. **Tune Unit**: Apply `tune_unit` to the assembled unit.
5. **Package Unit**: Run `package_unit` to finalize the product.
6. **Inspect Outputs**: Verify all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.
7. **Submit for Acceptance**: Use `finish_work_order` to submit the product-nova for validation.

## Cautions
- **Redundant Steps**: Avoid reusing completed operations (e.g., `activate_joint` again) to prevent workpiece scrapping.
- **Resource Constraints**: Monitor work units (24) and calls (32) to ensure sufficient resources for all steps.
- **Order Dependency**: Ensure `shape_joint` precedes `assemble_unit` to meet product-nova acceptance rules.
- **Submission Timing**: Only submit after confirming all required outputs are present in `available_outputs`.

Current observations and environment feedback always override this skill.