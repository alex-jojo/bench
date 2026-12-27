# Product Orion Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble pre-processed components and apply final packaging/tuning steps to meet product-orion acceptance criteria.

## Possible Strategies
1. Verify required pre-processed components (assembly-station, shaped joint, activated joint, treated core, formed core) are available.
2. Execute tuning and packaging operations if not already present.
3. Submit completed product via `finish_work_order` when all acceptance outputs are validated.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `tune_unit` → `package_unit` to ensure compatibility with product-orion requirements.
- **Component Availability**: Pre-processed outputs (e.g., `assemble_unit`, `shape_joint`) are treated as available for reuse.
- **Output Validation**: Confirm all required outputs (`package_unit`, `tune_unit`) are present in `available_outputs` before submission.

## Execution Checklist
1. **Check Available Outputs**: Confirm `assemble_unit` (already present) and other pre-processed components are available.
2. **Run Tuning**: Execute `tune_unit` to generate `tuning-station` output (required for product-orion).
3. **Run Packaging**: Execute `package_unit` to generate `packaging-station` output (required for product-orion).
4. **Validate Outputs**: Ensure `tune_unit` and `package_unit` outputs are present in `available_outputs`.
5. **Submit**: Use `finish_work_order` to submit the completed product-orion when all acceptance criteria are met.

## Cautions
- Avoid redundant operations (e.g., re-running `assemble_unit` if already completed).
- Monitor work units for required steps (`tune_unit` and `package_unit` each cost 1 work unit).
- If `tune_unit` or `package_unit` fail, verify prerequisites (e.g., `calibrate_bench` output is present).
- Use `inspect` to confirm `available_outputs` and remaining resources before submission.