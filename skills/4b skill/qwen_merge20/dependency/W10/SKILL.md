

```markdown
# Skill: Work Order Processing for Target Outputs

## Application Procedure

1. **Start with Available Stock**: Begin with the starting_stock outputs provided for the workpiece. These include `treat_core`, `activate_joint`, `form_core`, `assemble_unit`, and `shape_joint` (as per observed instances).

2. **Determine Target Output**: Identify the target output required by the work order (e.g., `output:treat_core`, `output:form_core`, `output:assemble_unit`, etc.).

3. **Process Required Tools**:
   - **`treat_core`**: Directly apply if the target is `output:treat_core`. No prior processing required.
   - **`form_core`**: Apply if the target is `output:form_core` and `treat_core` is available in starting stock.
   - **`assemble_unit`**: Apply if the target is `output:assemble_unit` and both `form_core` and `treat_core` are available.
   - **`activate_joint`**: Apply if the target is `output:activate_joint` and no prior outputs are present.
   - **`shape_joint`**: Apply if the target is `output:shape_joint` and `activate_joint` is available.
   - **`calibrate_bench`**: Apply if the target is `output:calibrate_bench` and both `treat_core` and `form_core` are available. **Note**: Some instances indicate this may fail due to unobserved prerequisites.
   - **`tune_unit`**: Apply if the target is `output:tune_unit` and `form_core`, `assemble_unit`, `shape_joint`, `treat_core`, and `activate_joint` are available. **Note**: Some instances indicate this may fail due to unobserved prerequisites.
   - **`package_unit`**: Apply if the target is `output:package_unit` and `tune_unit` is available. **Note**: This is required for delivery acceptance in some cases.

4. **Submit When Ready**:
   - Use `finish_work_order` if the target is a local or product order and all required outputs are present.
   - Use `deliver` if the target is a delivery order and all required outputs are present.

5. **Inspect and Validate**: Use the `inspect` tool to verify available outputs and ensure all required outputs for the target are present before submission.

## Conditional Rules

- **`treat_core`**:
  - **Applies**: Directly to produce `output:treat_core`.
  - **Prerequisite**: None (available in starting stock).
  - **Failure**: None (no prerequisites to fail).

- **`form_core`**:
  - **Applies**: To produce `output:form_core` when `treat_core` is available in starting stock.
  - **Prerequisite**: `treat_core` must be present.
  - **Failure**: If `treat_core` is missing (e.g., in instances where `treat_core` is not in starting stock).

- **`assemble_unit`**:
  - **Applies**: To produce `output:assemble_unit` when `form_core` and `treat_core` are available.
  - **Prerequisite**: Both `form_core` and `treat_core` must be present.
  - **Failure**: If either prerequisite is missing (e.g., in instances where `form_core` is not processed).

- **`activate_joint`**:
  - **Applies**: To produce `output:activate_joint` when no prior outputs are present.
  - **Prerequisite**: None (available in starting stock).
  - **Failure**: None (no prerequisites to fail).

- **`shape_joint`**:
  - **Applies**: To produce `output:shape_joint` when `activate_joint` is available.
  - **Prerequisite**: `activate_joint` must be present.
  - **Failure**: If `activate_joint` is missing (e.g., in instances where `activate_joint` is not in starting stock).

- **`calibrate_bench`**:
  - **Applies**: To produce `output:calibrate_bench` when `treat_core` and `form_core` are available.
  - **Prerequisite**: Both `treat_core` and `form_core` must be present.
  - **Failure**: If either prerequisite is missing (e.g., in instances where `calibrate_bench` fails due to unobserved dependencies).

- **`tune_unit`**:
  - **Applies**: To produce `output:tune_unit` when `form_core`, `assemble_unit`, `shape_joint`, `treat_core`, and `activate_joint` are available.
  - **Prerequisite**: All five outputs must be present.
  - **Failure**: If any prerequisite is missing (e.g., in instances where `tune_unit` fails due to unobserved dependencies).

- **`package_unit`**:
  - **Applies**: To produce `output:package_unit` when `tune_unit` is available.
  - **Prerequisite**: `tune_unit` must be present.
  - **Failure**: If `tune_unit` is missing (e.g., in instances where `package_unit` is required for delivery but not processed).

## Resolved Cases

- **`treat_core`**: Directly produces `output:treat_core` with no prior processing needed.
- **`form_core`**: Requires `treat_core` from starting stock.
- **`assemble_unit`**: Requires `form_core` and `treat_core`.
- **`activate_joint`**: Directly produces `output:activate_joint` when no prior outputs are present.
- **`shape_joint`**: Requires `activate_joint` from starting stock.
- **`calibrate_bench`**: Requires `treat_core` and `form_core`.
- **`tune_unit`**: Requires `form_core`, `assemble_unit`, `shape_joint`, `treat_core`, and `activate_joint`.
- **`package_unit`**: Requires `tune_unit`.

## Unresolved Cases

- **`calibrate_bench`**: May fail due to unobserved prerequisites (e.g., `assemble_unit` or `form_core` not being in the correct sequence).
- **`tune_unit`**: May fail due to unobserved prerequisites (e.g., `tune_unit` requiring an unlisted input or specific tool state).
- **`package_unit`**: May fail if `tune_unit` is not processed, even if all other prerequisites are met.
- **`deliver`**: May fail if `package_unit` is required for delivery but not processed, even if other outputs are present.

## Notes

- **Submission**: Use `finish_work_order` for local/product orders and `deliver` for delivery orders when all required outputs are present.
- **Inspection**: Always use `inspect` to verify available outputs and ensure all required outputs for the target are present before submission.
- **Failure Handling**: If a step fails due to missing prerequisites, the work order ends. Repeating a failed step scraps the workpiece.
```