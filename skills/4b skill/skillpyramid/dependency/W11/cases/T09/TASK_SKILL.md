# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized process pattern for product delivery, emphasizing sequential processing with prerequisite dependencies and final submission via legal tools.

## Possible Strategies
Follow the required processing steps in order, ensuring all prerequisites are met before proceeding to the next operation. Use the deliver tool once the product meets the target.

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Emphasizes sequential processing with prerequisite dependencies and final submission.
- **dependency-w11-r01**: Confirms that `treat_core` is required to produce the target output `output:treat_core`.
- **dependency-w11-r07**: Validates the sequence of steps (shape_joint → calibrate_bench → tune_unit → finish_work_order) for the target.
- **dependency-w11-r02**: Highlights the necessity of `form_core` when the treated core is available.
- **dependency-w11-r10**: Establishes the dependency chain for product delivery, including `treat_core`, `shape_joint`, and `tune_unit`.
- **dependency-w11-r08**: Confirms the order of processing (shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver).

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (pre-supplied but required for subsequent steps).
2. **Form Core**: Execute `form_core` to generate `output:form_core` using the treated core (available in starting stock).
3. **Treat Core**: Run `treat_core` to produce `output:treat_core`, which is a prerequisite for `form_core`.
4. **Shape Joint**: Use `shape_joint` to generate `output:shape_joint`, which is required for the target.
5. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`, ensuring fixture readiness.
6. **Assemble Unit**: Run `assemble_unit` to create `output:assemble_unit`, combining core and joint components.
7. **Tune Unit**: Use `tune_unit` to produce `output:tune_unit`, ensuring optimal performance.
8. **Package Unit**: Execute `package_unit` to generate `output:package_unit`, preparing the product for delivery.
9. **Deliver**: Submit the product via `deliver` once all required outputs are confirmed in `available_outputs`.

## Cautions
- **Single-Use Processing**: Repeating completed operations scrapes the workpiece. Ensure each step is performed only once.
- **Prerequisite Chain**: Missing inputs in the dependency chain invalidate the workflow. Verify all required outputs are available before proceeding.
- **Starting Stock Reuse**: Pre-processed outputs can be reused as inputs but not reprocessed. Only use `treat_core` and `activate_joint` as needed.
- **Submission Rules**: Use `deliver` only when all required outputs are confirmed in `available_outputs`. Avoid using `finish_work_order` unless explicitly required by the target.
- **Work Unit Management**: Each processing step consumes one work unit. Monitor remaining work units to avoid exceeding limits.
- **Order Compliance**: Follow the specified sequence of operations to prevent scrapping the workpiece and ensure successful delivery.