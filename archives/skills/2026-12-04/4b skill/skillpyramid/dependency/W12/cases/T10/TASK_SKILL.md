# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for applying tools in a specific sequence to generate and deliver a qualified product, adhering to acceptance criteria.

## Possible Strategies
- Leverage the pre-supplied `treated_core` output as a starting point.
- Execute tools in the order dictated by the acceptance rules to ensure all required outputs are generated.
- Monitor work units and release candidates to avoid resource shortages.

## Retrieved Lessons
- **product-delivery-process**: Sequential processing workflow to generate and deliver a qualified product.
- **sequential-processing-workflow**: Step-order execution pattern to ensure all required intermediate outputs are met before final submission.

## Execution Checklist
1. **Calibrate Bench**: Run `calibrate_bench` to produce `calibrate_bench` output. This ensures fixture calibration before subsequent steps.
2. **Form Core**: Run `form_core` to produce `form_core` output using the pre-supplied `treated_core` as input.
3. **Assemble Unit**: Run `assemble_unit` to produce `assemble_unit` output, requiring `form_core` and `shape_joint` (ensure `shape_joint` is completed before this step).
4. **Activate Joint**: Run `activate_joint` to produce `activate_joint` output, which is required for final tuning.
5. **Package Unit**: Run `package_unit` to produce `package_unit` output, finalizing the product for delivery.

## Cautions
- Ensure all required outputs (`form_core`, `assemble_unit`, `package_unit`, etc.) are generated in the correct order.
- Monitor work units and release candidates to avoid irreversible failures.
- Do not skip steps unless explicitly allowed by the rules (e.g., reordering independent operations).
- Verify all outputs are present via `inspect` before submission.

Current observations and environment feedback always override this skill.