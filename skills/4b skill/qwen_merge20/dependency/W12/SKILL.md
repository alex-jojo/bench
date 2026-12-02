

```markdown
# Skill: W12 Work Order Processing

## Application Procedure
1. **Start with available outputs** from `starting_stock`.
2. **Check required outputs** for the target (e.g., `output:assemble_unit`, `output:package_unit`).
3. **Execute tools in sequence**, ensuring all prerequisites are met.
4. **Use `inspect`** to verify outputs and operations before submission.
5. **Submit via `finish_work_order`** only when all required outputs are present.
6. **End the work order** upon successful submission or failure due to missing prerequisites.

---

## Conditional Rules

### 1. **Required Outputs for Target**
- **Product-orion**: Requires `output:assemble_unit`, `output:package_unit`, and all intermediate outputs (`form_core`, `treat_core`, `calibrate_bench`, `tune_unit`, `shape_joint`, `activate_joint`).
- **Deliver**: Requires all outputs in the acceptance rule (e.g., `assemble_unit`, `package_unit`).

### 2. **Tool Execution Conditions**
- **`treat_core`**:
  - Required if `output:treat_core` is not in `starting_stock`.
  - Produces `output:treat_core` directly, fulfilling the target if no further steps are needed.
- **`form_core`**:
  - Required if `output:form_core` is not in `starting_stock`.
  - Depends on `output:treat_core` (from `treat_core` or `starting_stock`).
- **`assemble_unit`**:
  - Required if `output:assemble_unit` is not in `starting_stock`.
  - Depends on `output:form_core` and `output:shape_joint`.
- **`calibrate_bench`**:
  - Required if `output:calibrate_bench` is not in `starting_stock`.
  - No explicit dependencies listed, but may be required for product-orion acceptance.
- **`tune_unit`**:
  - Required if `output:tune_unit` is not in `starting_stock`.
  - Depends on `output:assemble_unit` (from `assemble_unit` or `starting_stock`).
- **`package_unit`**:
  - Required if `output:package_unit` is not in `starting_stock`.
  - Depends on `output:assemble_unit` and `output:calibrate_bench`.

### 3. **Prerequisite Checks**
- **`form_core`** fails if `output:treat_core` is missing (e.g., from `treat_core` or `starting_stock`).
- **`shape_joint`** fails if `output:assemble_unit` is missing (even if `output:treat_core` and `form_core` are present).
- **`package_unit`** fails if `output:assemble_unit` or `output:calibrate_bench` is missing.
- **`finish_work_order`** fails if any required output is missing (e.g., `assemble_unit`, `package_unit`).

### 4. **Special Cases**
- **Circular Dependency**: `assemble_unit` requires `output:assemble_unit` as an input. This creates a logical paradox, as the output must be produced before the tool can be executed. The system may resolve this by requiring `assemble_unit` to be completed in a loop, but this is untested.
- **Unresolved Dependencies**: 
  - `shape_joint` may require `output:assemble_unit` (even if it is completed).
  - `package_unit` may require `output:calibrate_bench` (even if it is completed).
  - `tune_unit` may require `output:calibrate_bench` (even if it is completed).

---

## Unresolved Cases
1. **`shape_joint` and `assemble_unit`**: The failure of `shape_joint` in R12 suggests it may require `output:assemble_unit` as an implicit prerequisite, even though it is completed. This is untested.
2. **`package_unit` and `assemble_unit`**: The failure of `package_unit` in R16-17 indicates it may require `output:assemble_unit` (even if it is completed), though this is not explicitly stated in the tool’s description.
3. **`assemble_unit` and `output:assemble_unit`**: The circular dependency of `assemble_unit` (requiring its own output as input) remains unresolved. The tool cannot be executed without the output it produces.
4. **`tune_unit` and `calibrate_bench`**: The failure of `tune_unit` in R15 suggests it may require `output:calibrate_bench` (even if it is completed), though this is not explicitly stated.

---

## Notes
- **Single-use processing**: Repeating a completed operation or using a missing prerequisite permanently scraps the workpiece.
- **Inspection**: Always use `inspect` to verify available outputs and operations before submission.
- **Submission**: Use `finish_work_order` only when all required outputs are present. Use `deliver` only if the target is a product-orion delivery.
- **Failed Submissions**: A failed submission (e.g., `publication_rejected`) indicates missing prerequisites, but does not affect other cases.

This skill synthesizes the observed rules, dependencies, and unresolved cases from the 20 sources, ensuring compliance with the task rules while accounting for exceptions and ambiguities.
```