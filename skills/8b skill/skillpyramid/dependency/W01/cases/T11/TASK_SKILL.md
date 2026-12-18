# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging pre-existing treated_core and formed_core outputs, executing required processing steps in an optimal order, and ensuring all acceptance criteria are met before final delivery.

## Possible Strategies
1. **Verify Starting Stock**: Confirm the presence of `treated_core` and `formed_core` in starting_stock.
2. **Core and Joint Preparation**: Execute `activate_joint` and `shape_joint` to prepare the joint.
3. **Assembly and Calibration**: Use `assemble_unit` with the pre-existing cores, followed by `calibrate_bench`.
4. **Final Processing**: Apply `tune_unit` and `package_unit` to finalize the product.
5. **Submission**: Use `deliver` once all required outputs are available.

## Retrieved Lessons
- **dependency-w01-r02**: Directly use `form_core` since `treated_core` is pre-existing, but additional steps like `activate_joint` and `shape_joint` may be required.
- **dependency-w01-r05**: The sequence `form_core → activate_joint → shape_joint → assemble_unit` is critical for product-luma acceptance, but this task may require additional steps.
- **dependency-w01-r08**: The delivery sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is optimal for product delivery.
- **dependency-w01-r19**: Core and joint processing (`treat_core → form_core → shape_joint → calibrate_bench → assemble_unit`) is necessary for product-nova, but this task may require additional steps.

## Execution Checklist
1. **Inspect Starting Stock**: Confirm `treated_core` and `formed_core` are present using `inspect`.
2. **Run activate_joint**: Produce `output:activate_joint` to prepare the joint.
3. **Run shape_joint**: Produce `output:shape_joint` using the activated joint.
4. **Run assemble_unit**: Produce `output:assemble_unit` with `treated_core` and `formed_core`.
5. **Run calibrate_bench**: Produce `output:calibrate_bench` to ensure fixture readiness.
6. **Run tune_unit**: Produce `output:tune_unit` to refine the product.
7. **Run package_unit**: Produce `output:package_unit` to finalize preparation.
8. **Deliver**: Submit the product using `deliver` once all outputs are available.

## Cautions
- **Work Unit Constraints**: Ensure sufficient work units (24 total) for all processing steps.
- **Prerequisite Dependencies**: Follow the correct sequence to avoid missing prerequisites (e.g., `activate_joint` before `shape_joint`).
- **Inspection Requirements**: Verify outputs after each processing step using `inspect`.
- **Starting Stock Limitations**: Only `treated_core` and `formed_core` are pre-existing; other steps must be executed explicitly.