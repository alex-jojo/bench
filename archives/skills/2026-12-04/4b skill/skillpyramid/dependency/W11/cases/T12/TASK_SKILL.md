# Product Orion Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package components using pre-existing outputs to meet product-orion acceptance criteria.

## Possible Strategies
1. Leverage pre-existing assembly-station output from starting stock.
2. Execute tuning process using calibrated fixture (from starting stock).
3. Execute packaging process using tuned unit and assembly-station output.
4. Submit completed product via finish_work_order.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Validate all required outputs before submission.
- **dependency-w11-r07**: Sequential operations (shape_joint → calibrate_bench → tune_unit → finish) ensure product acceptance.

## Execution Checklist
1. Confirm assembly-station output is available (already present in starting stock).
2. Execute `tune_unit` using calibrated fixture (from starting stock).
3. Execute `package_unit` using assembly-station output and tuned unit from step 2.
4. Submit completed product via `finish_work_order` after verifying all required outputs.

## Cautions
- Ensure `tune_unit` and `package_unit` have required inputs (calibrated fixture, assembly-station output) before execution.
- Verify work units are sufficient for processing steps (24 available).
- Do not repeat completed operations; inspect outputs before submission.
- Submit only when all required outputs (assembly-station, tuned unit, packaged unit) are present in `available_outputs`.

Current observations and environment feedback always override this skill.