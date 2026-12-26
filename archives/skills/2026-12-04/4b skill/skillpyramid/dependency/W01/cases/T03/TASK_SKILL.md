# Product Nova Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-nova by sequentially processing pre-processed core and joint components through assembly, calibration, tuning, and packaging.

## Possible Strategies
1. Use pre-processed core components (treated_core, formed_core) and activated joint (activated_joint) as starting materials.
2. Follow the sequence: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → finish_work_order.
3. Verify all required outputs (assemble_unit, package_unit, tune_unit) are present before submission.

## Retrieved Lessons
- **product-creation-workflow**: Core processing (treat_core → form_core) is already complete via starting stock. Joint activation (activated_joint) is pre-supplied.
- **dependency-w01-r08**: The sequence shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver is sufficient for product-nova acceptance.
- **dependency-w01-r07**: Assemble_unit and tune_unit are critical for product-nova qualification, requiring treated_core, formed_core, and activated_joint.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` using the pre-supplied `activated_joint` (no additional inputs required).
2. **Assemble Unit**: Run `assemble_unit` with `treated_core` and `formed_core` from starting stock.
3. **Calibrate Bench**: Run `calibrate_bench` to prepare for final steps (independent of other operations).
4. **Tune Unit**: Run `tune_unit` to finalize product adjustments.
5. **Package Unit**: Run `package_unit` to complete product packaging.
6. **Submit**: Use `finish_work_order` to submit the assembled, calibrated, and packaged product for acceptance.

## Cautions
- **Resource Efficiency**: Limit operations to required steps to avoid work unit exhaustion.
- **No Redundancy**: Skip steps like `form_core` or `treat_core` since they are already in starting stock.
- **Order Dependency**: Ensure `shape_joint` precedes `assemble_unit`, and `tune_unit` follows `assemble_unit`.
- **Final Check**: Confirm all required outputs (`assemble_unit`, `package_unit`, `tune_unit`) are present before submission.

Current observations and environment feedback always override this skill.