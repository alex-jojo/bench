

# Synthesized Skill: Product Assembly and Submission Workflow for W01

## Application Procedure
1. **Inspect Starting Stock**: Confirm available outputs (`starting_stock`) and remaining work units.
2. **Process Core Components**:
   - If `output:treat_core` is not present, execute `treat_core` directly.
   - If `output:form_core` is required but missing, execute `form_core` (requires `treat_core` in starting_stock).
3. **Prepare Joints**:
   - Execute `shape_joint` (requires `output:activate_joint` in starting_stock or prior activation).
   - Execute `activate_joint` if `output:activate_joint` is missing.
4. **Calibrate and Assemble**:
   - Execute `calibrate_bench` if not already in starting_stock.
   - Execute `assemble_unit` (requires `form_core` and `shape_joint`).
5. **Finalize Product**:
   - Execute `tune_unit` (requires `assemble_unit`).
   - Execute `package_unit` (requires `assemble_unit` and `tune_unit`).
6. **Submit**:
   - Use `finish_work_order` if targeting a local or product output.
   - Use `deliver` if targeting delivery acceptance (requires all product outputs and packaging).

## Conditional Rules
- **Core Dependencies**:
  - `form_core` requires `treat_core` in starting_stock or prior completion.
  - `assemble_unit` requires `form_core` and `shape_joint` (both must be completed).
- **Joint Requirements**:
  - `shape_joint` requires `output:activate_joint` (may be in starting_stock or generated via `activate_joint`).
  - `activate_joint` can be executed independently if no prior steps are needed.
- **Submission Rules**:
  - `deliver` requires all product outputs (`assemble_unit`, `tune_unit`, `package_unit`, `calibrate_bench`, `shape_joint`, `form_core`, `treat_core`).
  - `finish_work_order` requires all outputs specified in the target acceptance rule (e.g., `product-nova` needs `assemble_unit`, `tune_unit`, `calibrate_bench`, etc.).

## Unresolved Cases
- **Untested Dependencies**:
  - Whether `calibrate_bench` must precede `assemble_unit` or if it can be reordered.
  - If `package_unit` is a strict prerequisite for `tune_unit` or if it can be executed afterward.
- **Alternative Sequences**:
  - Whether `tune_unit` can be executed before `package_unit` (not tested in this instance).
  - If `treat_core` is a prerequisite for `form_core` or if they can be executed in reverse order.
- **Edge Cases**:
  - The role of `activate_joint` in product acceptance (present in starting_stock but not explicitly required in all cases).
  - Whether `publication_rejected` errors are caused by missing outputs or resource constraints (e.g., work_units).

## Notes
- **Single-Use Processing**: Repeating a completed operation (e.g., re-running `form_core`) permanently scraps the workpiece.
- **Resource Constraints**: Ensure sufficient work_units for all required steps; insufficient units render processing ineffective.
- **Submission Validation**: Always inspect `available_outputs` before submission to confirm all prerequisites are met.