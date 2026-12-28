# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized process pattern for product delivery, emphasizing sequential processing with prerequisite dependencies and final submission via legal tools.

## Possible Strategies
Begin with the pre-existing treated core, follow required processing steps in order, and finalize with delivery submission.

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Establishes the need for sequential processing with prerequisite dependencies.
- **dependency-w11-r02**: Confirms that `form_core` is required to produce the formed core from the treated core.
- **dependency-w11-r08**: Validates the order of processing steps (shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver).

## Execution Checklist
1. **Verify Starting Stock**: Confirm the presence of `output:treat_core` (already available).
2. **Run Form Core**: Execute `form_core` to generate `output:form_core` using the treated core.
3. **Assemble Unit**: Run `assemble_unit` with the formed core to produce `output:assemble_unit`.
4. **Package Unit**: Use `package_unit` to create `output:package_unit` from the assembled unit.
5. **Submit for Delivery**: Use `deliver` to finalize the product delivery once all required outputs are confirmed.

## Cautions
- Ensure all prerequisite steps are completed before proceeding.
- Monitor work units and calls to avoid resource exhaustion.
- Do not repeat completed operations, as this scraps the workpiece.
- Confirm all required outputs are present in `available_outputs` before submission.