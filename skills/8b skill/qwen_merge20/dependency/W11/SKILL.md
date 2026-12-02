

```markdown
# Comprehensive Work Order Processing Skill

## Application Procedure
1. **Initial Inspection**: Begin by using the `inspect` tool to verify available_outputs and remaining resources. Confirm which outputs are present in starting_stock and which operations have been completed.
2. **Target Analysis**: Determine the work order's target (e.g., `output:assemble_unit`, `product-orion`, or `deliver`). Check if the target requires specific outputs or a sequence of steps.
3. **Prerequisite Checks**: For each required output, verify if its prerequisites are met. Use `inspect` to confirm availability of intermediate outputs (e.g., `activate_joint` for `shape_joint`).
4. **Direct Production**: If a target output is directly producible without prerequisites (e.g., `treat_core` in starting_stock), execute the corresponding tool (`treat_core`) and submit via `finish_work_order`.
5. **Dependency Chains**: For outputs requiring prerequisites (e.g., `calibrate_bench` needing `activate_joint` and `shape_joint`), execute the prerequisite steps in the correct order before invoking the target tool.
6. **Submission**: Once all required outputs for the target are available, use `finish_work_order` (for local/product orders) or `deliver` (for delivery acceptance) to complete the work order.

---

## Conditional Rules

### 1. **Direct Output Production**
- **Rule**: If the target output is already in starting_stock (e.g., `treat_core`) and no further processing is required, directly use the corresponding tool (`treat_core`) and submit via `finish_work_order`.
- **Exception**: If the target output depends on other steps (e.g., `form_core` for `assemble_unit`), this rule does not apply.
- **Evidence**: Confirmed in R01 and R02 for `treat_core` and `form_core`.

### 2. **Prerequisite Dependency Chains**
- **Rule**: Execute prerequisites in the correct order. For example:
  - `shape_joint` requires `activate_joint` (R12).
  - `calibrate_bench` requires `activate_joint` and `shape_joint` (R06).
  - `assemble_unit` requires `form_core`, `shape_joint`, and `calibrate_bench` (R13).
- **Exception**: If a prerequisite is already in starting_stock (e.g., `activate_joint`), skip it unless explicitly required by the tool's rules.
- **Evidence**: Confirmed in R06 (calibrate_bench), R13 (assemble_unit), and R12 (shape_joint).

### 3. **Submission Validation**
- **Rule**: Use `finish_work_order` for local/product orders only after all required outputs are available. For delivery acceptance, use `deliver` only if all outputs in the delivery rule are completed.
- **Exception**: If a target output is incomplete (e.g., missing `package_unit`), submission will fail (R18).
- **Evidence**: Confirmed in R03 (direct submission) and R19 (package_unit requirement).

### 4. **Avoid Redundant Processing**
- **Rule**: Do not reprocess outputs already in starting_stock (e.g., `treat_core`). Doing so scraps the workpiece (R20).
- **Exception**: If a tool modifies an existing output (e.g., quality checks), it may still be necessary in some contexts.
- **Evidence**: Confirmed in R20 (redundant `treat_core` execution).

### 5. **Sequential Processing for Complex Targets**
- **Rule**: For product orders like `product-orion`, execute the sequence: `shape_joint → calibrate_bench → tune_unit` (R07). Ensure all required outputs (e.g., `assemble_unit`, `package_unit`) are completed before submission.
- **Exception**: If the target requires fewer steps (e.g., `assemble_unit` alone), adjust the sequence accordingly.
- **Evidence**: Confirmed in R07 (product-orion) and R10 (delivery workflow).

---

## Unresolved Cases

### 1. **Hidden Dependencies**
- **Possibility**: Some tools may require unobserved prerequisites (e.g., `form_core` for `treat_core` in R01). This skill does not address such cases.
- **Evidence**: R01 notes that `treat_core` could depend on `form_core` in other scenarios.

### 2. **Alternative Processing Orders**
- **Possibility**: Steps like `calibrate_bench` or `tune_unit` might be reordered in other workflows (R10).
- **Evidence**: R10’s success depends on the observed order, but other sequences may work.

### 3. **Optional Steps**
- **Possibility**: Some steps (e.g., `package_unit`) might be optional in different contexts (R19).
- **Evidence**: R19’s rejection confirms `package_unit` is required for delivery.

### 4. **Tool-Specific Constraints**
- **Possibility**: Tools like `calibrate_bench` may have hidden constraints (e.g., requiring specific output combinations) not documented in tool descriptions (R14).
- **Evidence**: R14’s failure suggests unobserved dependencies.

---

## Final Notes
- **Single-Use Constraint**: Repeating a completed operation (e.g., `treat_core`) permanently scraps the workpiece (R01).
- **Resource Management**: Prioritize steps that consume fewer work units and avoid unnecessary operations to minimize calls.
- **Inspect First**: Always use `inspect` to confirm prerequisites before executing tools to prevent failures (R20).
- **Submission Precision**: Use `finish_work_order` for product/local targets and `deliver` only for delivery acceptance to avoid rejection (R18).

This skill applies to the observed instance and its specific rules. It does not generalize to workflows with unobserved dependencies or alternative acceptance rules.
```