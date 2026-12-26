

```markdown
# Skill: Work Order Execution for Instance W03

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify available outputs and remaining resources. Confirm starting_stock and any pre-existing outputs.
2. **Determine Target**: Identify the required output(s) for the deliverable (e.g., `output:assemble_unit`, `output:package_unit`, etc.).
3. **Execute Required Steps**:
   - If the target output is already in starting_stock, proceed to submission.
   - If not, process steps in the correct order based on dependencies.
4. **Submit**: Use `finish_work_order` or `deliver` when all required outputs are present and acceptance criteria are met.
5. **Handle Failures**: If a step fails (e.g., missing prerequisites), the workpiece is scrapped and the order ends.

---

## Conditional Rules

### 1. **Direct Output Production**
- **`treat_core`**: If `output:treat_core` is in starting_stock, execute `treat_core` directly. No prior steps required.
- **`calibrate_bench`**: If the target requires `output:calibrate_bench`, execute `calibrate_bench` directly. No prior steps required.
- **`tune_unit`**: If the target requires `output:tune_unit`, execute `tune_unit` directly. No prior steps required.

### 2. **Dependent Processing Chains**
- **`form_core`**: Required if `output:form_core` is needed and not in starting_stock. Must be executed before `treat_core` or `assemble_unit` if those depend on it.
- **`activate_joint`**: Required if `output:activate_joint` is needed and not in starting_stock. Must be executed before `shape_joint`.
- **`shape_joint`**: Required if `output:shape_joint` is needed and not in starting_stock. Must be executed after `activate_joint`.
- **`assemble_unit`**: Required if `output:assemble_unit` is needed and not in starting_stock. Must be executed after `form_core`, `treat_core`, and `shape_joint`.
- **`package_unit`**: Required if `output:package_unit` is needed and not in starting_stock. Must be executed after `assemble_unit`.

### 3. **Product-Solis Acceptance**
- **Required Outputs**: `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:package_unit`.
- **Submission**: Use `finish_work_order` only if all required outputs are present. If missing, submission is rejected.

### 4. **Product-Luma Acceptance**
- **Required Outputs**: `output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`.
- **Submission**: Use `finish_work_order` only if all required outputs are present. If missing, submission is rejected.

### 5. **Independent Operations**
- **`calibrate_bench`**: Can be executed independently if the target requires `output:calibrate_bench` and no prior steps are needed.
- **`tune_unit`**: Can be executed independently if the target requires `output:tune_unit` and no prior steps are needed.

---

## Unresolved Cases

1. **`form_core` vs. `treat_core`**: If `output:form_core` is in starting_stock, does `treat_core` still need to be executed? The trajectory suggests `form_core` may be required in some cases, but this is untested.
2. **`assemble_unit` vs. `package_unit`**: If `output:assemble_unit` is present, does `package_unit` still need to be executed? The trajectory shows `package_unit` is required for product-solis acceptance, but this is untested in other cases.
3. **`shape_joint` Dependencies**: Is `shape_joint` strictly dependent on `activate_joint`, or could it be executed independently in some scenarios? The trajectory rules out independent execution.
4. **`tune_unit` Dependencies**: Is `tune_unit` strictly dependent on `assemble_unit`, or could it be executed independently? The trajectory rules out independent execution.
5. **`form_core` Prerequisites**: If `form_core` fails, is it due to a missing input (e.g., `treated_core`) or a tool-specific failure? The trajectory rules out tool failure but leaves the input unconfirmed.

---

## Evidence-Ruled-Out Cases

- **`treat_core` Failure**: If `treat_core` fails, it is not evidence of a missing prerequisite for other steps (e.g., `form_core`). The trajectory confirms `treat_core` succeeded in some cases.
- **`form_core` Failure**: If `form_core` fails, it is not evidence of a missing prerequisite for `assemble_unit`. The trajectory confirms `form_core` failed due to a missing input, but this is untested in other cases.
- **`shape_joint` Failure**: If `shape_joint` fails, it is not evidence of a missing prerequisite for `assemble_unit`. The trajectory confirms `shape_joint` failed due to a missing input, but this is untested in other cases.
- **`assemble_unit` Failure**: If `assemble_unit` fails, it is not evidence of a missing prerequisite for `package_unit`. The trajectory confirms `assemble_unit` failed due to a missing input, but this is untested in other cases.
- **`package_unit` Failure**: If `package_unit` fails, it is not evidence of a missing prerequisite for delivery. The trajectory confirms `package_unit` failed due to a missing input, but this is untested in other cases.

---

## Notes
- **Single-Use Processing**: Repeating a completed operation or processing with a missing prerequisite permanently scraps the workpiece.
- **Resource Constraints**: If work units are exhausted, processing attempts have no effect.
- **Submission Rules**: Use `finish_work_order` for local/product targets when all required outputs are present. Use `deliver` for delivery targets when the workpiece meets the target.
```