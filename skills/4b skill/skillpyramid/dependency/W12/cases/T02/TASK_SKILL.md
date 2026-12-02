# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by executing the tuning station tool when the activated joint is available in the starting stock.

## Possible Strategies
- Directly run the `tune_unit` tool since the `activated_joint` is already present in the starting stock.
- Submit the output via `finish_work_order` after confirming the output is generated.

## Retrieved Lessons
- **product-delivery-process**: Sequential execution of required tools to generate and deliver a qualified product.
- **sequential-processing-workflow**: Step-by-step processing for product delivery, ensuring all required outputs are met.

## Execution Checklist
1. **Confirm the activated joint is available** (already present in starting stock).
2. **Run the tuning station tool** (`tune_unit`) to produce `output:tune_unit`.
3. **Submit the output** via `finish_work_order` after successful processing.

## Cautions
- Ensure no missing prerequisites; the activated joint must be present for the tuning station to function.
- Do not attempt to re-order independent operations unless explicitly allowed by the rules.
- Verify that all required outputs are present in `available_outputs` before submission.