# Product Delivery Workflow with Sequential Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing required processing steps, validating prerequisites, and ensuring all outputs meet acceptance rules.

## Possible Strategies
1. Validate starting stock contains `form_core` and `treat_core` (already present)
2. Execute `shape_joint` to produce shaped joint (prerequisite for assembly)
3. Calibrate fixture using `calibrate_bench` 
4. Assemble unit using `assemble_unit` with available core outputs
5. Tune assembled unit via `tune_unit`
6. Package final product with `package_unit`
7. Submit via `deliver` when all required outputs are available

## Retrieved Lessons
- **dependency-w02-r02**: Directly use `form_core` and `treat_core` from starting stock without redundant steps
- **sequential-prerequisite-validation**: Enforce strict dependency order to prevent missing prerequisites
- **dependency-w02-r08**: Required delivery sequence includes `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`

## Execution Checklist
1. **Confirm prerequisites**: 
   - `form_core` and `treat_core` must be present in starting stock
   - No missing_processing_prerequisite errors
2. **Execute operations in sequence**:
   - `shape_joint` (produces shaped joint)
   - `calibrate_bench` (produces calibrated fixture)
   - `assemble_unit` (requires formed core from starting stock)
   - `tune_unit` (finalizes adjustments)
   - `package_unit` (prepares for delivery)
3. **Final validation**:
   - Inspect `available_outputs` to confirm all required outputs are present
   - Ensure remaining_calls > 0 before submission
4. **Submit**:
   - Use `deliver` tool when all outputs meet acceptance criteria

## Cautions
- **Strict order enforcement**: Rearranging steps causes prerequisite failures
- **Resource management**: 24 work units required for full sequence (32 calls available)
- **Premature submission**: Submitting without complete outputs results in rejection
- **Dynamic dependencies**: Acceptance rules may require additional outputs beyond sequence
- **No parallel execution**: Dependent operations must execute sequentially

Current observations and environment feedback always override this skill.