

```markdown
# Work Order Skill: Produce Product-Vela

## Application Procedure
1. **Start with Starting Stock**: Begin with the provided starting_stock (`treat_core`, `activate_joint`, `form_core`).
2. **Process Tools in Required Sequence**: Execute tools in the order dictated by their dependencies and acceptance rules.
3. **Check Outputs**: After each tool execution, verify the produced output is available in `available_outputs`.
4. **Submit When Ready**: Use `deliver` or `finish_work_order` only when all required outputs for the target are present.

---

## Conditional Rules

### 1. **Treated Core Output (`output:treat_core`)**  
- **Required**: No prerequisites.  
- **Action**: Directly apply `treat_core` to produce the output.  
- **Note**: This is sufficient for the target if no further processing is needed (e.g., for a simple work order).

### 2. **Formed Core Output (`output:form_core`)**  
- **Required**: `treat_core` must be available.  
- **Action**: Execute `form_core` to produce the output.  
- **Note**: If `form_core` fails (e.g., due to missing `calibrate_bench`), the workpiece is scrapped.

### 3. **Activated Joint Output (`output:activate_joint`)**  
- **Required**: No prerequisites.  
- **Action**: Directly apply `activate_joint` to produce the output.  
- **Note**: This is a starting stock item and may be used as a prerequisite for other tools.

### 4. **Shaped Joint Output (`output:shape_joint`)**  
- **Required**: `activate_joint` must be available.  
- **Action**: Execute `shape_joint` to produce the output.  
- **Note**: If `shape_joint` fails (e.g., due to missing `form_core`), the workpiece is scrapped.

### 5. **Assemble Unit Output (`output:assemble_unit`)**  
- **Required**: `form_core` must be available.  
- **Action**: Execute `assemble_unit` to produce the output.  
- **Note**: If `assemble_unit` fails (e.g., due to missing `treat_core`), the workpiece is scrapped.

### 6. **Calibrate Bench Output (`output:calibrate_bench`)**  
- **Required**: No prerequisites (independent tool).  
- **Action**: Execute `calibrate_bench` to produce the output.  
- **Note**: This is optional and may be used in sequences requiring calibration for acceptance.

### 7. **Tune Unit Output (`output:tune_unit`)**  
- **Required**: `form_core` and `shape_joint` must be available.  
- **Action**: Execute `tune_unit` to produce the output.  
- **Note**: If `tune_unit` fails (e.g., due to missing `assemble_unit`), the workpiece is scrapped.

### 8. **Package Unit Output (`output:package_unit`)**  
- **Required**: `treat_core` and `assemble_unit` must be available.  
- **Action**: Execute `package_unit` to produce the output.  
- **Note**: This is required for delivery acceptance (`deliver`).

### 9. **Delivery (`deliver`)**  
- **Required**: All outputs in the acceptance rule must be present.  
- **Action**: Use `deliver` to submit the product for acceptance.  
- **Note**: If any required output is missing (e.g., `package_unit`), the submission is rejected.

---

## Resolved Cases

- **Treated Core**: Directly use `treat_core` for the target.  
- **Formed Core**: Use `form_core` after `treat_core`.  
- **Assemble Unit**: Use `assemble_unit` after `form_core`.  
- **Package Unit**: Use `package_unit` after `treat_core` and `assemble_unit`.  
- **Deliver**: Only valid when all required outputs (e.g., `package_unit`) are present.

---

## Unresolved Cases

- **Form Core Dependency**: `form_core` may require `calibrate_bench` as an implicit prerequisite (not explicitly stated in tool descriptions).  
- **Tune Unit Dependency**: `tune_unit` may require additional inputs (e.g., `assemble_unit`) not explicitly listed.  
- **Package Unit Necessity**: Whether `package_unit` is optional in some scenarios (e.g., if delivery rules are relaxed).  
- **Tool Order Variability**: Alternative sequences (e.g., calibrate before shape) may be valid but untested.  

---

## Conflicts and Resolution

- **Treat Core vs. Form Core**:  
  - `treat_core` is sufficient for the treated core output.  
  - `form_core` is required for the formed core output when `treat_core` is available.  
  - No conflict; each tool serves distinct outputs.  

- **Assemble Unit vs. Calibrate Bench**:  
  - `assemble_unit` requires `form_core`.  
  - `calibrate_bench` is independent but may be used in sequences requiring calibration.  
  - No conflict; both can be executed in parallel.  

- **Deliver vs. Finish Work Order**:  
  - `deliver` is used for product-vela delivery.  
  - `finish_work_order` is used for local orders.  
  - No conflict; each tool serves different targets.  

---

## Final Notes

- **Single-Use Processing**: Once a tool is executed, its output is fixed. Repeating it scraps the workpiece.  
- **Work Units**: Use only the available work units (initially 24, 5 spent in the trajectory).  
- **Inspection**: Use `inspect` to confirm available outputs and operations completed.  
- **Submission**: Only use `deliver` or `finish_work_order` when all acceptance rules are met.  

This skill ensures minimal steps, correct dependencies, and adherence to the instance’s fixed rules.
```