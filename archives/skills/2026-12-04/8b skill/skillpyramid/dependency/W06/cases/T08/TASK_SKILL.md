# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by reusing shaped joint from shared operation, assembling unit using treated core and shaped joint, then submitting for acceptance.

## Possible Strategies
1. Reuse shaped joint from shared operation using `activate_joint` (already present in starting_stock).
2. Assemble unit using treated core (already present) and shaped joint.
3. Submit the final product using `finish_work_order`.

## Retrieved Lessons
- **dependency-w06-r05**: Reuse shaped joint from shared operation, then assemble unit using treated core and shaped joint.
- **dependency-w06-r01**: Treated core is already present in starting_stock, so no need to reprocess it.
- **dependency-w06-r02**: Form core is not required if treated core is already available.

## Execution Checklist
1. **Check Prerequisites**: Confirm `output:activate_joint` is available (already present in starting_stock).
2. **Run Joint Shaping**: Execute `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).
3. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (requires `output:shape_joint` and `treat_core` from starting_stock).
4. **Submit for Acceptance**: Use `finish_work_order` to submit the completed product.

## Cautions
- Ensure `output:activate_joint` is available before running `shape_joint`.
- Verify `output:shape_joint` is available before executing `assemble_unit`.
- Confirm `treat_core` is present in starting_stock (already confirmed).
- Do not repeat any steps after success, as processing is single-use.
- Monitor remaining work units and calls to avoid exceeding resource limits.