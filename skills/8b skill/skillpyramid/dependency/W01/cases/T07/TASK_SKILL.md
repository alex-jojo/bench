# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a product delivery task by executing required processing steps and submitting the final product using the `deliver` tool.

## Possible Strategies
1. Execute missing processing steps (`assemble_unit`, `tune_unit`) using direct single-output processing.
2. Verify all required outputs are available via `inspect`.
3. Submit the completed product for delivery using the `deliver` tool.

## Retrieved Lessons
- **dependency-w01-r05**: Confirm required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) are available before submission.
- **dependency-w01-r20**: Ensure all outputs in the product acceptance rule are completed before delivery.
- **direct-single-output-processing**: Execute tools directly when prerequisites are already satisfied.

## Execution Checklist
1. **Check Prerequisites**: Confirm `form_core`, `activate_joint`, `shape_joint`, and `treated_core` are available from starting stock.
2. **Run Assemble Unit**: Execute `assemble_unit` to produce `assemble_unit` output (costs 1 work unit).
3. **Run Tune Unit**: Execute `tune_unit` to produce `tune_unit` output (costs 1 work unit).
4. **Inspect Outputs**: Use `inspect` to verify `assemble_unit` and `tune_unit` are in `available_outputs`.
5. **Submit for Delivery**: Use `deliver` to submit the completed product once all required outputs are confirmed.

## Cautions
- Repeating completed operations (e.g., `assemble_unit`) will scrap the workpiece.
- Ensure `work_units` (24) are sufficient for required steps (2 units used).
- Only use `deliver` for submission; `finish_work_order` is reserved for local targets.
Current observations and environment feedback always override this skill.