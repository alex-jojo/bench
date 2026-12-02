# Product Orion Assembly Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce a qualified product-orion by executing the necessary processing steps and submitting the final product via the designated tool.

## Possible Strategies
Follow the sequence of core formation, treatment, joint shaping, activation, assembly, and packaging to meet product-orion acceptance criteria. Ensure all required outputs are generated and validated before submission.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Ensure all outputs in the acceptance rule are present before submission.
- **dependency-w11-r07**: Sequential operations (shape_joint → calibrate_bench → tune_unit) are critical, but assembly and packaging steps are also required for product-orion.

## Execution Checklist
1. **Form Core**: Execute `form_core` to generate `output:form_core`.
2. **Treat Core**: Execute `treat_core` to generate `output:treat_core`.
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`.
4. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint`.
5. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit`.
6. **Package Unit**: Execute `package_unit` to generate `output:package_unit`.
7. **Validate Outputs**: Use `inspect` to confirm all required outputs are present in `available_outputs`.
8. **Submit Product**: Use `finish_work_order` to submit the product for acceptance.

## Cautions
- Ensure all steps are completed in order; skipping or reordering steps may result in missing prerequisites.
- Resource constraints (work units, calls) may limit parallel processing.
- If `inspect` reveals missing outputs, the workpiece is scrapped. Reuse available outputs where possible.
- The sequence of `shape_joint`, `calibrate_bench`, and `tune_unit` is critical but not explicitly tied to product-orion outputs; verify their necessity through `inspect`.
- Always validate outputs before submission to avoid permanent failure.