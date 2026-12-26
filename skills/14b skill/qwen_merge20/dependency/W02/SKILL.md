

# Synthesized Skill: Product Assembly and Output Generation Workflow

## Application Procedure
1. **Inspection First**: Always use `inspect` to verify available outputs and completed operations before initiating new processing.
2. **Prerequisite Validation**: Confirm all required prerequisites for the target output are present in `starting_stock` or generated via prior steps.
3. **Minimal Processing**: Execute only the processing steps necessary to fulfill the target output, avoiding redundant operations.
4. **Sequential Execution**: Follow the required order of operations for the target product (e.g., `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` for `product-luma` or `product-nova`).
5. **Submission**: Use `finish_work_order` or `deliver` only after all required outputs are confirmed via inspection and all acceptance rules are satisfied.

---

## Conditional Rules

### **Core-Related Processing**
- **`form_core`**: Requires `output:treat_core` in `starting_stock` or as a prior output. Fails if `treat_core` is missing.
- **`treat_core`**: Can be executed directly on unprocessed starting stock if the target is `output:treat_core`. No prerequisites required.
- **`assemble_unit`**: Requires `output:form_core` and `output:calibrate_bench` to be completed before execution. Fails if either is missing.

### **Joint-Related Processing**
- **`activate_joint`**: Can be executed directly on unprocessed starting stock if the target is `output:activate_joint`. No prerequisites required.
- **`shape_joint`**: Requires `output:activate_joint` as a prerequisite. Fails if `activate_joint` is missing.
- **`calibrate_bench`**: Can be executed directly on unprocessed starting stock if the target is `output:calibrate_bench`. No prerequisites required.

### **Product Assembly**
- **`product-nova`**: Requires sequential execution of:
  1. `treat_core`
  2. `form_core`
  3. `activate_joint`
  4. `shape_joint`
  5. `calibrate_bench`
  6. `assemble_unit`
  7. `tune_unit`
  8. `finish_work_order`
  - Fails if any step is skipped or reordered without confirmation of prerequisites.
- **`product-luma`**: Requires:
  1. `treat_core`
  2. `form_core`
  3. `shape_joint`
  4. `calibrate_bench`
  5. `assemble_unit`
  6. `package_unit`
  7. `deliver`
  - Fails if `output:package_unit` is missing or if steps are not executed in the specified order.

### **Delivery Requirements**
- **`deliver`**: Requires `output:package_unit` and all other outputs in the product's acceptance rule. Fails if `output:package_unit` is missing.

---

## Unresolved Cases
1. **Prerequisite Ambiguity**:
   - **`assemble_unit`**: Unclear if `output:calibrate_bench` is strictly required or if other tools (e.g., `tune_unit`) could substitute in different configurations.
   - **`shape_joint`**: Unclear if `output:activate_joint` is the only prerequisite or if `output:treat_core` could also be required in some scenarios.
2. **Order Flexibility**:
   - **`calibrate_bench` vs. `form_core`**: Evidence does not confirm whether these steps can be reordered without affecting product acceptance.
   - **`tune_unit` and `package_unit`**: Unclear if these steps are universally required for all product types or if they can be omitted in specific cases.
3. **Tool Dependencies**:
   - **`tune_unit`**: No explicit prerequisites are defined in tool descriptions, but failures suggest untested dependencies (e.g., `assemble_unit` or `package_unit`).

---

## Constraints
- **Single-Use Processing**: Repeating a completed operation or processing with a missing prerequisite permanently scrapps the workpiece and ends the order.
- **Resource Limits**: Each processing attempt costs 1 work unit. If no work units remain, processing has no effect.
- **Submission Rules**: `finish_work_order` or `deliver` must be used only when the workpiece meets the target's acceptance rules. Submission ends the order immediately.