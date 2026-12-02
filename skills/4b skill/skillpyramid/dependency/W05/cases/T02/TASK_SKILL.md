# Product-Vela Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product assembly with sequential processing to generate a qualified product-vela through core formation, treatment, and final packaging.

## Possible Strategies
1. **Core Preparation**: Start with core treatment (`treat_core`) to generate `output:treat_core`, then form the core (`form_core`) using this output.
2. **Joint Activation**: Activate the joint (`activate_joint`) to generate `output:activate_joint`, then shape it (`shape_joint`) using the activated joint.
3. **Assembly**: Assemble the unit (`assemble_unit`) using the formed core, shaped joint, and activated joint.
4. **Final Adjustments**: Calibrate the bench (`calibrate_bench`), tune the unit (`tune_unit`), and package the final product (`package_unit`).
5. **Submission**: Submit the completed product via `finish_work_order` to confirm acceptance.

## Retrieved Lessons
- **dependency-w05-r09**: Core processing sequence requires `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in order.
- **dependency-w05-r05**: `assemble_unit` requires `form_core`, `shape_joint`, and `activate_joint` as inputs.
- **dependency-w05-r11**: `form_core` requires `treat_core` as input, which must be generated first.

## Execution Checklist
1. **Inspect** available_outputs to confirm no prior processing has occurred (starting_stock is empty).
2. **Run `treat_core`** to produce `output:treat_core` (required for `form_core`).
3. **Run `form_core`** using `output:treat_core` as input.
4. **Run `activate_joint`** to generate `output:activate_joint`.
5. **Run `shape_joint`** using `output:activate_joint`.
6. **Run `assemble_unit`** with `form_core`, `shape_joint`, and `activate_joint`.
7. **Run `calibrate_bench`** to prepare fixtures for final steps.
8. **Run `tune_unit`** to adjust the assembled product.
9. **Run `package_unit`** to finalize the product.
10. **Submit via `finish_work_order`** to complete the work order.

## Cautions
- **Prerequisite Checks**: Ensure all required outputs (e.g., `treat_core`, `activate_joint`) are available before proceeding to the next step.
- **Resource Management**: Monitor work_units and avoid redundant operations that consume resources without producing required outputs.
- **Order Sensitivity**: The sequence of operations (e.g., `calibrate_bench` before `assemble_unit`) is critical for acceptance; deviations may fail delivery.
- **Error Handling**: If `form_core` fails due to missing prerequisites (e.g., `treat_core`), restart from `treat_core` to regenerate required inputs.

Current observations and environment feedback always override this skill.