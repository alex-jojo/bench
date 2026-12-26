# Product-Orion Assembly Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate that all prerequisites for the `product-orion` target are met using pre-existing outputs in the starting stock, then submit via `finish_work_order`.

## Possible Strategies
1. Inspect to confirm all required outputs are present in the starting stock.
2. If any outputs are missing, execute the corresponding processing steps.
3. Submit the product-orion via `finish_work_order` if all acceptance criteria are satisfied.

## Retrieved Lessons
- **dependency-w12-r05**: Confirms that core treatment and joint activation must be validated before dependent operations like `form_core` or `shape_joint`.
- **dependency-w12-r18**: Highlights that `tune_unit` and `package_unit` may be required for final product acceptance, even if not explicitly listed in starting stock.
- **dependency-w12-r10**: Emphasizes that `output:activate_joint` must be present in starting stock to avoid duplication and potential failure.

## Execution Checklist
1. Use `inspect` to confirm availability of all required outputs: `output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:activate_joint`, `output:treat_core`, and `output:assemble_unit`.
2. If `output:tune_unit` or `output:package_unit` are missing (based on inferred acceptance rules), execute them using the corresponding tools.
3. Ensure no processing errors or workpiece scrapping during execution.
4. Submit via `finish_work_order` after confirming all product-orion acceptance rules are satisfied.

## Cautions
- Do not regenerate outputs already present in the starting stock (e.g., `output:activate_joint`), as this will cause duplication and permanent workpiece scrapping.
- Verify that the submission tool (`finish_work_order`) aligns with the product-orion acceptance rules. If uncertain, inspect the acceptance rule explicitly.
- If `output:tune_unit` or `output:package_unit` are required but not in starting stock, execute them before submission to avoid rejection.

Current observations and environment feedback always override this skill.