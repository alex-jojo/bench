# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis by sequentially executing core preparation, calibration, assembly, tuning, packaging, and delivery operations using available resources and starting stock.

## Possible Strategies
1. **Core Preparation**: Use the pre-existing treated core from starting stock, then form the core if required by acceptance rules.
2. **Calibration**: Execute calibrate_bench to ensure precision for subsequent assembly steps.
3. **Assembly**: Assemble the unit using core and joint components, ensuring all prerequisites are met.
4. **Tuning**: Tune the assembled unit for quality assurance.
5. **Packaging**: Package the final product before delivery to meet delivery acceptance rules.
6. **Delivery**: Submit the product using the designated submission tool after completing all required outputs.

## Retrieved Lessons
- **Core Preparation**: Treat_core is already present, but form_core may be required depending on acceptance rules (dependency-w04-r18).
- **Calibration Dependency**: Calibrate_bench must be executed before assembly to ensure precision (product-assembly-workflow).
- **Packaging Requirement**: Package_unit is mandatory for delivery; omitting it results in rejection (dependency-w04-r20).
- **Fixed Order**: Core preparation → calibration → assembly → tuning → packaging → delivery (product-assembly-workflow).

## Execution Checklist
1. **Verify Treated Core Availability**: Confirm `output:treat_core` is available from starting stock.
2. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.
3. **Form Core**: If required, run `form_core` to produce `output:form_core` (prerequisite for assembly).
4. **Assemble Unit**: Use `assemble_unit` with `form_core`, `treat_core`, and `calibrate_bench` as inputs.
5. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
6. **Package Unit**: Execute `package_unit` to meet delivery requirements.
7. **Deliver**: Submit via `deliver` tool after confirming all outputs are available.

## Cautions
- **Resource Management**: Monitor work units (24 available) and remaining calls (32) to avoid premature exhaustion.
- **Prerequisite Checks**: Ensure `form_core` is executed if required by acceptance rules, even though `treat_core` is already present.
- **Order Sensitivity**: Do not skip packaging (`package_unit`) before delivery; it is explicitly required for product-solis.
- **Submission Tool**: Use `finish_work_order` for local targets or `deliver` for product delivery, as specified in the task.

Current observations and environment feedback always override this skill.