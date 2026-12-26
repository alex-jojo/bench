# Product Delivery Workflow with Pre-Existing Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product when the treated core is already present in starting stock, ensuring all required outputs are completed in optimal sequence.

## Possible Strategies
1. Confirm the treated core is available from starting stock (no processing required).
2. Process form_core and activate_joint to meet deliver requirements.
3. Execute shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit in sequence.
4. Submit final product for delivery using the deliver tool.

## Retrieved Lessons
- **Avoid redundant processing** on pre-existing outputs (e.g., treat_core is already present, so skip its tool).
- **Sequential processing** is critical: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver.
- **Pre-requisites** for deliver include form_core and activate_joint, which must be processed if not present in starting stock.

## Execution Checklist
1. **Confirm treated_core availability** via `inspect` (already present in starting stock).
2. **Process form_core** if not available: `form_core` (costs 1 work unit).
3. **Process activate_joint** if not available: `activate_joint` (costs 1 work unit).
4. **Process shape_joint**: `shape_joint` (costs 1 work unit).
5. **Process assemble_unit**: `assemble_unit` (costs 1 work unit).
6. **Process calibrate_bench**: `calibrate_bench` (costs 1 work unit).
7. **Process tune_unit**: `tune_unit` (costs 1 work unit).
8. **Process package_unit**: `package_unit` (costs 1 work unit).
9. **Submit for delivery**: `deliver` (costs 0 work units).

## Cautions
- Do not reprocess `treat_core` as it is already present in starting stock.
- Ensure `form_core` and `activate_joint` are processed if missing, as they are prerequisites for deliver.
- Monitor remaining work units (initially 24, decreases by 1 per step).
- Avoid skipping steps in the sequence; missing prerequisites will cause deliver failure.