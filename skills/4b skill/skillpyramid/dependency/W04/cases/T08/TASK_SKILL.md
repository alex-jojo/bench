# Product-Solis Qualification Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified *product-solis* by executing sequential toolchain steps, leveraging pre-existing starting stock and required processing tools.

## Possible Strategies
1. **Form Core**: Use the `form_core` tool to generate the required `output:form_core` (since it's not in starting stock).
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`.
4. **Assemble Unit**: Use `assemble_unit` to create the assembled unit.
5. **Tune Unit**: Run `tune_unit` to produce the tuned unit.
6. **Package Unit**: Execute `package_unit` to finalize the product.
7. **Submit**: Use `finish_work_order` to submit the product for acceptance.

## Retrieved Lessons
- **Dependency-w04-r04**: Requires `form_core`, `treat_core`, `activate_joint`, and `shape_joint` for product-solis qualification.
- **Dependency-w04-r10**: Validates the sequence of `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `finish_work_order`.
- **Sequential-Toolchain**: Must follow dependency rules to ensure all required outputs are met.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (required for product-solis).
2. **Activate Joint**: Run `activate_joint` to generate `output:activate_joint`.
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
4. **Assemble Unit**: Run `assemble_unit` to create the assembled unit.
5. **Tune Unit**: Run `tune_unit` to produce the tuned unit.
6. **Package Unit**: Run `package_unit` to finalize the product.
7. **Inspect**: Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `activate_joint`, `shape_joint`) are available.
8. **Submit**: Use `finish_work_order` to submit the product for acceptance when all outputs are validated.

## Cautions
- **Resource Constraints**: Ensure work units are used efficiently (each processing step costs 1 work unit).
- **Order Dependency**: Follow the sequence `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` to avoid missing prerequisites.
- **Starting Stock**: Only `output:treat_core` is pre-existing; do not attempt to reprocess it.
- **Final Submission**: Use `finish_work_order` only when all required outputs are confirmed via `inspect`.

Current observations and environment feedback always override this skill.