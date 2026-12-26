# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly workflow for generating a qualified product-luma requiring sequential output generation and validation.

## Possible Strategies
Execute ordered core formation, joint processing, unit assembly, and packaging steps while validating intermediate outputs through inspection.

## Retrieved Lessons
- **sequential-prerequisite-fulfillment-for-product-assembly**: Establishes ordered output dependencies (treat_core → form_core → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit).
- **dependency-w09-r05**: Confirms form_core and assemble_unit are necessary when treat_core is pre-present (here, treat_core must be generated first).
- **dependency-w09-r18**: Highlights that incomplete output sets (e.g., missing assemble_unit) prevent submission, requiring full sequence completion.

## Execution Checklist
1. **Validate Starting Stock**: Confirm no outputs are present (`starting_stock` reports no processing operations performed).
2. **Generate Core Components**:
   - Run `treat_core` → Inspect to confirm `output:treat_core` is available.
   - Run `form_core` → Inspect to confirm `output:form_core` is available.
3. **Process Joints**:
   - Run `shape_joint` → Inspect to confirm `output:shape_joint` is available.
   - Run `activate_joint` → Inspect to confirm `output:activate_joint` is available.
4. **Assemble Functional Unit**:
   - Run `assemble_unit` → Inspect to confirm `output:assemble_unit` is available.
5. **Final Tuning and Packaging**:
   - Run `tune_unit` → Inspect to confirm `output:tune_unit` is available.
   - Run `package_unit` → Inspect to confirm `output:package_unit` is available.
6. **Final Validation**:
   - Use `inspect` to confirm all required outputs (`treat_core`, `form_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are in `available_outputs`.
7. **Submit**:
   - Use `finish_work_order` to submit the product-luma.

## Cautions
- **Avoid Repeating Operations**: Repeating completed steps (e.g., re-running `form_core`) will scrap the workpiece.
- **Resource Constraints**: Ensure 24 work units suffice for 7 processing steps (each costing 1 unit).
- **Output Order Matters**: Skipping steps (e.g., omitting `assemble_unit`) will fail submission.
- **Inspection Required**: Confirm outputs are available before proceeding to dependent steps (e.g., `assemble_unit` requires `form_core`).

Current observations and environment feedback always override this skill.