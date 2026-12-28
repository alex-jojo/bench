# Assemble-and-Tune Product-orion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and tune components using pre-processed starting stock to produce a qualified product-orion product.

## Possible Strategies
1. Use the pre-processed **formed core** and **shaped joint** from starting stock to assemble the unit via `assemble_unit`.
2. Tune the assembled unit via `tune_unit` to meet product-orion specifications.
3. Submit the finished product via `finish_work_order` once all required outputs are confirmed.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `assemble_unit` → `tune_unit` to ensure dependencies are met.
- **Starting Stock Reuse**: Utilize pre-processed outputs (formed core, shaped joint) to avoid redundant processing.
- **Submission Requirements**: Use `finish_work_order` only when all required outputs are present in `available_outputs`.

## Execution Checklist
1. **Verify Inputs**: Confirm **formed core** and **shaped joint** are available in starting stock.
2. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit`.
3. **Tune Unit**: Run `tune_unit` on the assembled unit to produce `output:tune_unit`.
4. **Submit Product**: Use `finish_work_order` to submit the finished product-orion once all outputs are confirmed.

## Cautions
- **Single-Use Processing**: Do not reprocess completed steps (e.g., `assemble_unit` or `tune_unit`).
- **Resource Management**: Ensure sufficient work units (24 available) for required operations.
- **Dependency Chain**: Skip unnecessary steps (e.g., `calibrate_bench`) if not required by the target’s acceptance rules.
- **Submission Timing**: Only call `finish_work_order` when all required outputs (`assemble_unit`, `tune_unit`) are present in `available_outputs`.

Current observations and environment feedback always override this skill.