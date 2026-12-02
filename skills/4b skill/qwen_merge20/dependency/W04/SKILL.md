

```markdown
# Skill: W04 Work Order Execution

## Application Procedure
To complete the work order, follow these steps to produce the required outputs and submit the product. Use the `inspect` tool to verify available outputs and operations. Execute tools in the order of dependencies, reusing available outputs. Submit via `finish_work_order` when all target outputs are confirmed.

---

## Conditional Rules

### 1. **Direct Production**
- **Target: `output:treat_core`**  
  - Use `treat_core` directly if the workpiece starts with no prior processing.  
  - **Output:** `output:treat_core`  
  - **Submission:** Use `finish_work_order` immediately after `treat_core` completes.

- **Target: `output:calibrate_bench`**  
  - Use `calibrate_bench` directly if no prior processing is required.  
  - **Output:** `output:calibrate_bench`  
  - **Submission:** Use `finish_work_order` after `calibrate_bench` completes.

- **Target: `output:tune_unit`**  
  - Use `tune_unit` directly if `calibrate_bench` is already in starting stock.  
  - **Output:** `output:tune_unit`  
  - **Submission:** Use `finish_work_order` after `tune_unit` completes.

---

### 2. **Sequential Core-Activation Workflow**
- **Target: `output:activate_joint`**  
  - Requires `output:treat_core` and `output:form_core`.  
  - **Steps:**  
    1. Execute `treat_core` (if not already available).  
    2. Execute `form_core` (requires `treat_core`).  
    3. Execute `activate_joint` (requires `form_core`).  
  - **Output:** `output:activate_joint`  
  - **Submission:** Use `finish_work_order` after `activate_joint` completes.

- **Target: `output:shape_joint`**  
  - Requires `output:assemble_unit`.  
  - **Steps:**  
    1. Execute `assemble_unit` (requires `treat_core`, `form_core`, `activate_joint`, `tune_unit`).  
    2. Execute `shape_joint` (requires `assemble_unit`).  
  - **Output:** `output:shape_joint`  
  - **Submission:** Use `finish_work_order` after `shape_joint` completes.

---

### 3. **Product-Solis Target**
- **Target: `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`**  
  - **Steps:**  
    1. Execute `treat_core` (if not available).  
    2. Execute `form_core` (requires `treat_core`).  
    3. Execute `activate_joint` (requires `form_core`).  
    4. Execute `assemble_unit` (requires `treat_core`, `form_core`, `activate_joint`, `tune_unit`).  
    5. Execute `shape_joint` (requires `assemble_unit`).  
  - **Output:** All four outputs must be confirmed via `inspect`.  
  - **Submission:** Use `finish_work_order` after all outputs are available.

---

### 4. **Product-Luma Target**
- **Target: `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:package_unit`**  
  - **Steps:**  
    1. Execute `treat_core` (if not available).  
    2. Execute `form_core` (requires `treat_core`).  
    3. Execute `activate_joint` (requires `form_core`).  
    4. Execute `assemble_unit` (requires `treat_core`, `form_core`, `activate_joint`, `tune_unit`).  
    5. Execute `shape_joint` (requires `assemble_unit`).  
    6. Execute `package_unit` (requires `assemble_unit`, `shape_joint`).  
  - **Output:** All six outputs must be confirmed via `inspect`.  
  - **Submission:** Use `finish_work_order` after all outputs are available.

---

### 5. **Failure Handling**
- **If a tool fails due to missing prerequisites:**  
  - The workpiece is permanently scrapped, and the order ends.  
  - Example: `form_core` fails if `treat_core` is missing.  
- **If `inspect` confirms outputs but submission fails:**  
  - The product may fail acceptance criteria (e.g., missing `package_unit` for product-luma).  
  - Use `inspect` to verify all required outputs before submission.

---

## Resolved Cases
- **`treat_core`** can be used directly for `output:treat_core` without prior steps.  
- **`form_core`** requires `treat_core` as a prerequisite.  
- **`assemble_unit`** requires `treat_core`, `form_core`, `activate_joint`, and `tune_unit`.  
- **`shape_joint`** requires `assemble_unit`.  
- **`package_unit`** requires `assemble_unit` and `shape_joint`.  

---

## Unresolved Cases
- Whether `assemble_unit` is strictly required for product-solis or product-luma.  
- Whether `calibrate_bench` is necessary for `tune_unit` in all scenarios.  
- Whether `tune_unit` can bypass `assemble_unit` if the calibrated fixture is pre-present.  
- Whether `shape_joint` can be executed without `assemble_unit` in alternate workflows.  

---

## Notes
- Always use `inspect` to confirm available outputs and operations.  
- Reuse starting_stock outputs where possible.  
- Submit via `finish_work_order` only when all target outputs are confirmed.  
- If submission fails, recheck dependencies and available outputs.
```