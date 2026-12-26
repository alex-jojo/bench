# Product-Vela Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package a qualified product-vela using pre-existing formed core, treated core, and activated joint outputs from the starting stock.

## Possible Strategies
Follow the core-processing sequence: assemble unit with available components → tune assembled unit → package tuned unit → submit via finish_work_order.

## Retrieved Lessons
- **form-core-output**: Confirmed that formed core and treated core outputs are already present in starting_stock, eliminating need for core-forming or treatment steps.
- **dependency-w06-r10**: Validated that assembly must occur after pre-processing steps (already satisfied by starting_stock).
- **dependency-w06-r20**: Confirmed packaging is required before delivery acceptance.

## Execution Checklist
1. **Verify Starting Stock**: Confirm presence of `output:form_core`, `output:treat_core`, and `output:activate_joint` via inspection.
2. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit).
3. **Tune Assembled Unit**: Run `tune_unit` to produce `output:tune_unit` (consumes 1 work unit).
4. **Package Tuned Unit**: Run `package_unit` to produce `output:package_unit` (consumes 1 work unit).
5. **Final Inspection**: Use `inspect` to confirm all required outputs (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.
6. **Submit**: Use `finish_work_order` to submit the completed product-vela.

## Cautions
- Do not repeat operations already completed in starting_stock (e.g., `form_core`, `treat_core`).
- Ensure sufficient work_units (minimum 3 remaining) before executing assembly, tuning, and packaging.
- Confirm all product-vela acceptance rule outputs are explicitly produced before submission.
- If any step fails, inspect `episode_completed_operations` to diagnose missing prerequisites.

Current observations and environment feedback always override this skill.