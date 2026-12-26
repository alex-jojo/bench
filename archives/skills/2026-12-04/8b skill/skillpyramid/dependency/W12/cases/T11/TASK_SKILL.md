# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps in optimal order when treated_core and formed_core are pre-available in starting stock.

## Possible Strategies
1. Execute calibration and joint activation directly from starting stock
2. Tune the assembled unit for quality
3. Assemble unit using pre-formed core and treated core
4. Package completed unit
5. Submit for delivery acceptance

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when inputs are available (treat_core, form_core)
- **dependency-w12-r02**: Form core directly from treated stock (already present)
- **dependency-w12-r14**: Calibrate bench when treat_core is present (already available)
- **dependency-w12-r07**: Require tune_unit before assembly to ensure functional alignment

## Execution Checklist
1. **Verify starting stock**: Confirm treated_core and formed_core are present
2. **Calibrate bench**: Execute `calibrate_bench` directly (no prerequisites)
3. **Activate joint**: Execute `activate_joint` directly (no prerequisites)
4. **Tune unit**: Run `tune_unit` to ensure functional alignment
5. **Assemble unit**: Execute `assemble_unit` with pre-formed core and treated core
6. **Package unit**: Run `package_unit` on assembled unit
7. **Deliver**: Submit using `deliver` tool for product acceptance

## Cautions
- Requires proper tool ordering to avoid processing conflicts
- Depends on pre-existing treated_core and formed_core in starting stock
- Limited work_units (24) necessitate efficient step sequencing
- Must complete all required outputs (assemble_unit, package_unit) before delivery
- Ensure all operations are verified via `inspect` before submission