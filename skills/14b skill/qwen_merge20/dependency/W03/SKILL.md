

# Skill: W03 Work Order Execution for Product Assembly and Delivery

## Application Procedure

1. **Identify Target Output**: Determine the required final output (e.g., `output:assemble_unit`, `output:package_unit`, or a product like `product-luma` or `product-solis`).
2. **Check Starting Stock**: Use `inspect` to verify which outputs are preloaded. Reuse these to avoid redundant processing.
3. **Execute Required Steps in Order**:
   - **Core Preparation**: If `output:treat_core` is needed, ensure `form_core` is completed first (R11). If `form_core` is not in starting_stock, execute `form_core` (R02).
   - **Joint Processing**: If `output:shape_joint` is required, execute `activate_joint` first (R12). If `output:activate_joint` is not in starting_stock, execute it directly (R03).
   - **Assembly**: Execute `assemble_unit` only after `shape_joint` is available (R14). Ensure `calibrate_bench` is in starting_stock or executed beforehand (R13).
   - **Post-Assembly Steps**: For delivery or advanced products, execute `tune_unit` (R07, R15) and `package_unit` (R16, R20) in sequence, ensuring all prerequisites are met.
4. **Validate Completion**: Use `inspect` to confirm all required outputs are in `available_outputs` and match the target’s acceptance rules.
5. **Submit**:
   - Use `finish_work_order` for local or product targets (e.g., `product-luma`).
   - Use `deliver` for delivery targets, ensuring `output:package_unit` is present (R20).

---

## Conditional Rules

| **Target**               | **Required Steps**                                                                 | **Prerequisites**                                                                 | **Submission Tool**         |
|--------------------------|------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|----------------------------|
| `output:treat_core`      | Directly execute `treat_core`                                                     | None (R01)                                                                       | `finish_work_order`        |
| `output:form_core`       | Execute `form_core` if not in starting_stock                                      | None (R02)                                                                       | `finish_work_order`        |
| `output:activate_joint`  | Directly execute `activate_joint`                                                 | None (R03)                                                                       | `finish_work_order`        |
| `output:shape_joint`     | Execute `shape_joint` after `activate_joint` is available                         | `output:activate_joint` (R12)                                                   | `finish_work_order`        |
| `product-solis`          | Execute `shape_joint` (R04). Ensure `output:activate_joint` is in starting_stock | `output:activate_joint` (R04)                                                   | `finish_work_order`        |
| `product-luma`           | `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` | `output:form_core`, `output:treat_core`, `output:activate_joint` (R05, R09)     | `finish_work_order`        |
| `deliver`                | Full sequence: `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` | `output:calibrate_bench`, `output:form_core`, `output:treat_core` (R08, R20)    | `deliver`                  |

---

## Unresolved Cases

- **Dependency Ambiguity**: 
  - Whether `calibrate_bench` is required for `tune_unit` or `assemble_unit` (R13, R15, R17).
  - Whether `tune_unit` or `package_unit` are prerequisites for `product-luma` (R19).
- **Order Flexibility**: 
  - Could `form_core` precede `treat_core` if dependencies are met (R11)? Unconfirmed.
  - Could `package_unit` be skipped for `product-luma` (R19)? Unconfirmed.
- **Redundant Steps**: 
  - Whether `assemble_unit` or `package_unit` are required for all product targets (e.g., `product-solis` vs. `product-luma`).
- **Starting Stock Variability**: 
  - If starting_stock includes `output:form_core` and `output:treat_core`, can `product-luma` be assembled without `activate_joint` (R10)? Unconfirmed.

---

## Preserved Actions

- **Inspect Before Submitting**: Always use `inspect` to verify `available_outputs` and completed operations (R04, R18).
- **Avoid Repeating Steps**: Repeating a completed operation scrapps the workpiece (R02, R11).
- **Use `finish_work_order` for Product Targets**: Confirm all acceptance rule outputs are met (R18, R19).

---

## Notes

- This skill assumes the observed dependencies from W03 but may require adjustment for other instances.
- If a step fails with `missing_processing_prerequisite`, inspect `available_outputs` and ensure all prerequisites are completed before retrying.