# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential workflow to produce and deliver a qualified product using core processing, joint shaping, assembly, and packaging steps.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` to produce the required `output:form_core` since `output:treat_core` is already available in the starting stock.
2. **Joint Processing**: Run `shape_joint` to create the shaped joint output.
3. **Unit Assembly**: Assemble components using `assemble_unit`.
4. **Final Packaging**: Package the completed unit with `package_unit`.
5. **Delivery Submission**: Use `deliver` to submit the product for acceptance once all required outputs are present.

## Retrieved Lessons
- **product-creation-pattern**: Core preparation (treat_core/form_core), joint processing (shape_joint/activate_joint), assembly (assemble_unit), and packaging (package_unit) are sequential steps.
- **dependency-w03-r08**: Qualified product delivery requires `shape_joint`, `assemble_unit`, and `package_unit` when `treat_core` and `calibrated_fixture` are pre-present.
- **dependency-w03-r05**: Valid sequence includes `treat_core → form_core → activate_joint → shape_joint → assemble_unit` for product-luma acceptance.

## Execution Checklist
- **form_core**: Run the core-forming station to produce `output:form_core` (required since `output:treat_core` is already present).
- **shape_joint**: Run the joint-shaping station to produce `output:shape_joint`.
- **assemble_unit**: Assemble components using the calibrated fixture and shaped joint.
- **package_unit**: Package the assembled unit into a finished product.
- **deliver**: Submit the completed product for delivery acceptance via `deliver`.

## Cautions
- Ensure `form_core` is executed first to generate the required output before proceeding.
- Verify all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `package_unit`) are present before submission.
- Do not repeat completed operations, as this permanently scraps the workpiece.
- The `treat_core` is already present in the starting stock, so no reprocessing is required.