

```markdown
# Skill: Work Order Processing for Instance W08

## Application Procedure
1. **Identify Target Output**: Determine the target output required by the work order (e.g., `output:treat_core`, `output:form_core`, etc.).
2. **Check Starting Stock**: Verify if the target output is already available in `starting_stock`. If yes, proceed to submission.
3. **Process Required Steps**: Execute the necessary processing tools in the correct sequence based on dependencies:
   - **`treat_core`**: Directly use if target is `output:treat_core` and no prior steps are needed.
   - **`form_core`**: Required if target is `output:form_core` and `output:treat_core` is available.
   - **`activate_joint`**: Directly use if target is `output:activate_joint`.
   - **`shape_joint`**: Required if target is `output:shape_joint` and `output:activate_joint` is available.
   - **`assemble_unit`**: Required if target is `output:assemble_unit` and `output:form_core`, `output:shape_joint`, and `output:treat_core` are available.
   - **`calibrate_bench`**: Required if target is `output:calibrate_bench` and `output:shape_joint` and `output:assemble_unit` are available.
   - **`tune_unit`**: Required if target is `output:tune_unit` and `output:assemble_unit` is available.
   - **`package_unit`**: Required if target is `output:package_unit` and `output:assemble_unit` and `output:calibrate_bench` are available.
   - **`deliver`/`finish_work_order`**: Execute only when all target outputs are present in `available_outputs`.
4. **Handle Failures**: If a step fails (e.g., due to missing prerequisites), the work order is terminated. Do not reprocess outputs already in `starting_stock`.

## Conditional Rules
- **`treat_core`**:
  - If target is `output:treat_core` and `starting_stock` contains `output:treat_core`, skip processing.
  - If target is `output:treat_core` and `starting_stock` lacks it, execute `treat_core`.
- **`form_core`**:
  - Required if target is `output:form_core` and `output:treat_core` is available in `starting_stock` or previously processed.
- **`activate_joint`**:
  - Directly execute if target is `output:activate_joint` and no prerequisites are needed.
- **`shape_joint`**:
  - Required if target is `output:shape_joint` and `output:activate_joint` is available in `starting_stock` or previously processed.
- **`assemble_unit`**:
  - Required if target is `output:assemble_unit` and `output:form_core`, `output:shape_joint`, and `output:treat_core` are available.
- **`calibrate_bench`**:
  - Required if target is `output:calibrate_bench` and `output:shape_joint` and `output:assemble_unit` are available.
- **`tune_unit`**:
  - Required if target is `output:tune_unit` and `output:assemble_unit` is available.
- **`package_unit`**:
  - Required if target is `output:package_unit` and `output:assemble_unit` and `output:calibrate_bench` are available.
- **`deliver`/`finish_work_order`**:
  - Execute only if all target outputs are present in `available_outputs` and no prerequisites are missing.

## Unresolved Cases
1. **`form_core` Failure (R11)**:
   - The `form_core` tool failed despite `output:activate_joint` and `output:shape_joint` being available. This suggests an untested prerequisite (e.g., `output:treat_core` or a calibration step) is required, but no evidence confirms this.
2. **`shape_joint` Failure (R12)**:
   - The `shape_joint` tool failed despite `output:form_core` and `output:treat_core` being available. This indicates an untested prerequisite (e.g., `output:activate_joint` or a calibration step) is required.
3. **`assemble_unit` Failure (R13/R14)**:
   - The `assemble_unit` tool failed due to missing `output:shaped_joint` or `output:form_core`. This highlights ambiguity in whether these outputs are strictly required or if alternative paths exist.
4. **`calibrate_bench` Failure (R15)**:
   - The `calibrate_bench` tool failed despite `output:form_core`, `output:activate_joint`, `output:shape_joint`, and `output:treat_core` being available. This suggests an untested prerequisite (e.g., a calibration tool or resource) is required.
5. **`package_unit` Failure (R17)**:
   - The `package_unit` tool failed despite `output:assemble_unit` and `output:calibrate_bench` being available. This indicates an untested prerequisite (e.g., `output:tune_unit` or a packaging resource) is required.
6. **Reprocessing Invalid (R20)**:
   - Reprocessing an output already in `starting_stock` (e.g., `treat_core`) is invalid and results in a failure. This rule is explicitly enforced but may conflict with cases where alternative workflows are untested.

## Notes
- **Single-Use Processing**: Repeating a completed operation or processing with a missing prerequisite permanently scraps the workpiece and ends the order.
- **Submission Rules**: Use `deliver` or `finish_work_order` only when all target outputs are present in `available_outputs`.
- **Inspection**: Use `inspect` to confirm available outputs and completed operations, but it does not resolve untested dependencies.
```