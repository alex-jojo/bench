# Product-Vela Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
PRODUCT_ASSEMBLY for a qualified product-vela, requiring sequential execution of core-forming, treatment, joint-shaping, and unit assembly with strict dependency ordering.

## Possible Strategies
Follow the core-forming → core-treatment → joint-shaping → calibration → assembly → packaging sequence, as validated by dependency-w05-r10's core treatment sequence and product-assembly-delivery-workflow's dependency abstraction. Verify all required outputs via inspection before submission.

## Retrieved Lessons
- **dependency-w05-r10**: Confirms that sequential execution of treat_core → form_core → shape_joint → calibrate_bench → assemble_unit → package_unit is valid for product delivery, though specific order flexibility remains unproven.
- **dependency-w05-r01**: Validates that treat_core can be executed directly when no prior processing exists, but this case requires form_core as a prerequisite.
- **product-assembly-delivery-workflow**: Emphasizes strict dependency chains and single-use processing constraints, requiring all acceptance rule outputs to be explicitly generated.

## Execution Checklist
1. **Form Core** (`form_core`): Generate `output:form_core` as the foundational step for product-vela.
2. **Treat Core** (`treat_core`): Generate `output:treat_core` using the formed core.
3. **Shape Joint** (`shape_joint`): Generate `output:shape_joint` for structural integrity.
4. **Calibrate Bench** (`calibrate_bench`): Ensure fixture calibration output is available.
5. **Assemble Unit** (`assemble_unit`): Combine components into a functional unit.
6. **Package Unit** (`package_unit`): Finalize product packaging.
7. **Verify Completion**: Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `calibrate_bench`, `assemble_unit`, `package_unit`) are present in `available_outputs`.
8. **Submit** (`finish_work_order`): Confirm all acceptance criteria are met and submit the product.

## Cautions
- **Single-Use Processing**: Repeating any operation (e.g., re-running `form_core`) will permanently scrap the workpiece.
- **Resource Constraints**: Ensure 6 work units are available (initial 24 units allow sufficient margin).
- **Strict Dependency Order**: Deviating from the sequence may invalidate intermediate outputs or trigger errors.
- **No Overlapping Operations**: Avoid concurrent processing steps to prevent conflicts.
- **Verify Pre-Existing Outputs**: If `treat_core` or `calibrate_bench` are already in starting_stock, skip their respective steps to conserve resources.

Current observations and environment feedback always override this skill.