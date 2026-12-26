# Product-Solis Sequential Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified *product-solis* by executing sequential toolchain steps to generate required outputs: `form_core`, `treat_core`, `shape_joint`, and `activate_joint`, followed by submission via `finish_work_order`.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` and `treat_core` to generate foundational outputs.
2. **Joint Processing**: Use `assemble_unit` to enable `shape_joint`, then activate the joint.
3. **Validation**: Inspect after each step to confirm intermediate outputs.
4. **Completion**: Submit the product when all required outputs are validated.

## Retrieved Lessons
- **Sequential Toolchain Execution**: Follow the order of `form_core` → `treat_core` → `assemble_unit` → `shape_joint` → `activate_joint` to ensure dependencies are met.
- **Dependency-W04-R03**: Validated sequence of `treat_core` → `form_core` → `activate_joint` confirms core processing flow.
- **Dependency-W04-R08**: Successful delivery requires all outputs in the acceptance rule, including `package_unit` and `tune_unit` if applicable, though they are not explicitly required for *product-solis*.

## Execution Checklist
1. **Run `form_core`** to produce `output:form_core` (no prerequisites required).
2. **Run `treat_core`** to produce `output:treat_core` (no prerequisites required).
3. **Run `assemble_unit`** to produce `output:assemble_unit` (required for `shape_joint`).
4. **Run `shape_joint`** to produce `output:shape_joint` (requires `assemble_unit`).
5. **Run `activate_joint`** to produce `output:activate_joint` (requires `form_core` and `treat_core`).
6. **Inspect** to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`) are available in `available_outputs`.
7. **Submit via `finish_work_order`** to complete the work order and end the task.

## Cautions
- **Missing Prerequisites**: Skipping `assemble_unit` before `shape_joint` will fail the `shape_joint` step, as it is a required dependency.
- **Work Unit Management**: Each tool consumes 1 work unit; ensure sufficient units (24 available) for all steps.
- **Redundant Operations**: Avoid unnecessary steps like `calibrate_bench` or `package_unit` unless explicitly required by the acceptance rules.
- **Inspection Timing**: Use `inspect` after each critical step to verify outputs before proceeding to the next tool.
- **Submission**: Only use `finish_work_order` when all required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.