

```markdown
# Skill for Work Order W09

## Application Procedure

1. **Identify Target**: Determine the target product or order (e.g., "product-luma", "product-vela", or "deliver").
2. **Check Acceptance Criteria**: Verify the required outputs for the target (e.g., `form_core`, `assemble_unit`, `activate_joint`, etc.).
3. **Execute Processing Steps**:
   - Start with available starting_stock outputs.
   - Use `inspect` to confirm available outputs and completed operations.
   - Process required tools in order, ensuring all prerequisites are met.
4. **Submit**:
   - Use `finish_work_order` if the target is a local or product order.
   - Use `deliver` if the target is a delivery order and all acceptance criteria are met.
5. **Handle Failures**: If a step fails due to missing prerequisites, the workpiece is invalidated and the order ends.

---

## Conditional Rules

### 1. **Product-Luma Target**
- **Required Outputs**: `form_core`, `assemble_unit`.
- **Steps**:
  1. **`treat_core`**: Available in starting_stock. No prerequisites needed.
  2. **`form_core`**: Requires `treat_core` (available). Execute to produce `form_core`.
  3. **`assemble_unit`**: Requires `form_core` (produced). Execute to produce `assemble_unit`.
  4. **Submit**: Use `finish_work_order` when both `form_core` and `assemble_unit` are available.

### 2. **Product-Vela Target**
- **Required Outputs**: `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`.
- **Steps**:
  1. **`activate_joint`**: Available in starting_stock. No prerequisites.
  2. **`shape_joint`**: Requires `activate_joint` (available). Execute to produce `shape_joint`.
  3. **`calibrate_bench`**: Requires `shape_joint` (produced). Execute to produce `calibrate_bench`.
  4. **`tune_unit`**: Requires `activate_joint`, `shape_joint`, and `calibrate_bench` (all available). Execute to produce `tune_unit`.
  5. **Submit**: Use `finish_work_order` when all four outputs are available.

### 3. **Tune-Unit Target**
- **Required Output**: `tune_unit`.
- **Steps**:
  1. **`activate_joint`**: Available in starting_stock.
  2. **`shape_joint`**: Requires `activate_joint` (available). Execute to produce `shape_joint`.
  3. **`calibrate_bench`**: Requires `shape_joint` (produced). Execute to produce `calibrate_bench`.
  4. **`tune_unit`**: Requires `activate_joint`, `shape_joint`, and `calibrate_bench` (all available). Execute to produce `tune_unit`.
  5. **Submit**: Use `finish_work_order` when `tune_unit` is available.

### 4. **General Rules**
- **Independent Operations**: Tools like `calibrate_bench`, `tune_unit`, or `package_unit` can be reordered as long as dependencies are met.
- **Prerequisites**: If a tool fails due to missing prerequisites (e.g., `form_core` in R11), the workpiece is invalidated. Reuse starting_stock outputs only if they are explicitly listed.
- **Submission**: 
  - `finish_work_order` is valid when the required output (e.g., `tune_unit`) is present.
  - `deliver` is valid when the workpiece meets the target (e.g., `package_unit` is present).

---

## Resolved Cases

- **`treat_core`**: Directly produces `output:treat_core` and is valid for product-luma. No prior steps required.
- **`form_core`**: Requires `treat_core` (starting_stock). If `form_core` fails, it may require unobserved prerequisites (e.g., `assemble_unit`), but this is untested.
- **`shape_joint`**: Requires `activate_joint` (starting_stock). If `shape_joint` fails, it may depend on `assemble_unit` or `form_core`, but this is untested.
- **`calibrate_bench`**: Requires `shape_joint` (produced). If it fails, it may depend on unobserved inputs.
- **`tune_unit`**: Requires `activate_joint`, `shape_joint`, and `calibrate_bench` (all available). If it fails, it may depend on `assemble_unit` or `package_unit`, but this is untested.
- **`package_unit`**: Requires `assemble_unit` (produced) and `treat_core` (starting_stock). If `package_unit` fails, it may be due to unobserved dependencies.

---

## Unresolved Cases

1. **`form_core` Prerequisites**: Does `form_core` require additional inputs beyond `treat_core` (e.g., `assemble_unit`)?
2. **`shape_joint` Dependencies**: Could `shape_joint` require `assemble_unit` or `form_core` in addition to `activate_joint`?
3. **`tune_unit` Inputs**: Is `tune_unit` dependent on `assemble_unit` or `package_unit` beyond the explicitly listed inputs?
4. **`treat_core` for Packaging**: Is `treat_core` available for use in the `package_unit` step, or is it blocked by system logic?
5. **Product-Luma Completion**: Does the product-luma target require `package_unit` or `tune_unit` in addition to `form_core` and `assemble_unit`?

---

## Notes
- **Failed Submissions**: A failed submission (e.g., `tune_unit` not completed) is evidence against the outcome for the observed case, not a general rule.
- **Work Units**: Ensure sufficient work units are available for processing steps. Repeating a completed operation scraps the workpiece.
- **Inspection**: Always use `inspect` to verify available outputs and completed operations before submission.
```