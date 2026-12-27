

```markdown
# Work Order Execution Skill for Instance W07

## Application Procedure
1. **Start with Starting Stock**: Begin with all outputs listed in `starting_stock` (e.g., `treat_core`, `activate_joint`, `shape_joint`).
2. **Determine Target Requirements**: Identify the target output required for submission (e.g., `output:treat_core`, `output:assemble_unit`, `output:package_unit`).
3. **Follow Prerequisite Sequence**:
   - For **`output:treat_core`**: Execute `treat_core` directly.
   - For **`output:assemble_unit`**: Complete `treat_core → form_core → activate_joint → shape_joint → assemble_unit`.
   - For **`output:package_unit`**: Ensure `assemble_unit`, `tune_unit`, and `calibrate_bench` are completed before executing `package_unit`.
   - For **`output:product-nova`**: Complete `treat_core → form_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit`.
4. **Submit via `finish_work_order` or `deliver`**:
   - Use `finish_work_order` if the target is a **local order** (e.g., `output:assemble_unit`).
   - Use `deliver` if the target is a **product/delivery order** (e.g., `output:package_unit`).
5. **Handle Failures**:
   - If a tool fails due to missing prerequisites (e.g., `form_core` requires `activated_joint` and `shape_joint`), retry only if the missing input is explicitly available.
   - If a tool fails with "missing_processing_prerequisite" (e.g., `form_core` in R11), investigate for unobserved dependencies (e.g., calibration steps).

## Conditional Rules
- **`treat_core`**: Required only for `output:treat_core`. No prerequisites beyond starting stock.
- **`form_core`**: Requires `treated_core` (from starting stock) and `shape_joint` (from prior steps).
- **`assemble_unit`**: Requires `form_core`, `treat_core`, `activate_joint`, and `shape_joint`.
- **`package_unit`**: Requires `assemble_unit`, `tune_unit`, and `calibrate_bench`.
- **`calibrate_bench`**: Requires `form_core`, `treat_core`, and `activate_joint` (from starting stock).
- **`tune_unit`**: Requires `assemble_unit` and `treat_core` (from starting stock).
- **`deliver`**: Only applicable if `package_unit` is completed and all acceptance rules are met.

## Unresolved Cases
1. **`form_core` Dependency**: The `form_core` tool may require an unobserved prerequisite (e.g., calibration or intermediate output) not explicitly listed in the tool's description.
2. **`assemble_unit` Prerequisites**: The `assemble_unit` step may require additional inputs (e.g., `tune_unit` or `calibrate_bench`) not explicitly stated in the rules.
3. **`package_unit` Requirements**: The `package_unit` step may depend on an unobserved intermediate state (e.g., a calibrated fixture or specific sequence of operations).
4. **Order of Operations**: The sequence of `calibrate_bench` and `tune_unit` relative to `assemble_unit` is not definitively proven in the sources.
5. **`finish_work_order` vs. `deliver`**: The choice between these tools depends on whether the target is a local order (e.g., `assemble_unit`) or a product/delivery order (e.g., `package_unit`).

## Notes
- **Single-Use Processing**: Once a tool is executed, its output is fixed. Repeating it or using it with missing prerequisites scraps the workpiece.
- **Work Unit Constraints**: Actions cost work units; if none remain, processing has no effect.
- **Inspection**: Use `inspect` to confirm available outputs and infer prior steps if needed.
- **Submission**: Only submit when the workpiece meets the target’s acceptance rules (e.g., all required outputs are present).

This skill synthesizes the observed sequences, dependencies, and edge cases from the 20 sources, prioritizing minimal steps and adherence to the instance’s rules.
```