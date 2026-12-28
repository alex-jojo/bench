# Assemble and Package Luma Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a luma product using pre-existing activated joint and treated core outputs, then submit for acceptance.

## Possible Strategies
1. Use the pre-existing `treated_core` to form the core via `form_core`.
2. Assemble the unit using the formed core and activated joint via `assemble_unit`.
3. Submit the completed product via `finish_work_order` as no further processing is required.

## Retrieved Lessons
- **product-processing-workflow**: Sequential processing of core and joint components is required.
- **dependency-w09-r05**: `form_core` and `assemble_unit` are sufficient for product-luma acceptance, bypassing tuning and packaging.

## Execution Checklist
1. **Form Core**: Run `form_core` to shape the treated core into a final form (requires `treated_core` from starting stock).
2. **Assemble Unit**: Run `assemble_unit` to combine the formed core with the activated joint (requires `form_core` output).
3. **Submit Product**: Use `finish_work_order` to submit the assembled unit as the qualified product-luma.

## Cautions
- Ensure `form_core` and `assemble_unit` are executed in sequence to meet acceptance criteria.
- No work units are consumed during submission (`finish_work_order`).
- Avoid unnecessary steps like `tune_unit` or `package_unit` as they are not required for this product.
- Verify that `form_core` and `assemble_unit` are the only required outputs for acceptance.