# Product-Luma Assembly, Tuning, and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package a product-luma using pre-existing components and required tools, ensuring all acceptance criteria are met.

## Possible Strategies
1. **Leverage Starting Stock**: Use pre-existing formed core, calibrated fixture, activated joint, and treated core as inputs.
2. **Sequential Processing**: Execute assemble_unit → tune_unit → package_unit in order to generate required outputs.
3. **Submit for Acceptance**: Use `finish_work_order` after completing all required steps.

## Retrieved Lessons
- **Sequential Toolchain Execution**: Follow the order of `assemble_unit` → `tune_unit` → `package_unit` to ensure dependencies are met.
- **Pre-Existing Stock Utilization**: The calibrated fixture and activated joint are already available, reducing redundant processing.
- **Product-Luma Workflow**: Acceptance requires outputs from `assemble_unit`, `tune_unit`, and `package_unit`.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the formed core and activated joint (from starting stock) to produce `output:assemble_unit`.
2. **Tune Unit**: Run `tune_unit` using the assembled unit output to produce `output:tune_unit`.
3. **Package Unit**: Run `package_unit` using the tuned unit output to produce `output:package_unit`.
4. **Submit for Acceptance**: Use `finish_work_order` to submit the packaged product for final validation.

## Cautions
- Ensure all prerequisites (e.g., formed core, activated joint) are available before initiating each step.
- Avoid redundant processing of pre-existing outputs (e.g., `calibrate_bench` is not required here).
- Monitor work units and calls to minimize waste; each processing step costs 1 work unit.
- If `inspect` reveals missing outputs, re-evaluate the sequence or add missing steps.

Current observations and environment feedback always override this skill.