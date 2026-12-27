

```markdown
# Skill: Product Assembly and Submission Workflow

## Application Procedure

1. **Inspect Initial State**: Use `inspect` to verify available outputs and starting stock. This confirms prerequisites and identifies missing components.
2. **Process Required Steps**: Execute tools in sequence based on dependencies and target requirements. Reuse available outputs where possible.
3. **Submit When Ready**: Use `finish_work_order` or `deliver` only when all required outputs for the target are present and no prerequisites are missing.

---

## Conditional Rules

### 1. **Treat Core (output:treat_core)**
- **Direct Use**: If the target requires `output:treat_core` and it is already in the starting stock, execute `treat_core` directly. This is valid when no other processing steps are needed.
- **Dependency**: If `treat_core` is required as a prerequisite for another tool (e.g., `form_core`), ensure it is processed before proceeding.

### 2. **Form Core (output:form_core)**
- **Required**: Execute `form_core` only if `output:treat_core` is not already present in the starting stock or if it is explicitly required by the target.
- **Dependency**: `form_core` requires `treat_core` as a prerequisite. If `treat_core` is missing, this step will fail.

### 3. **Activate Joint (output:activate_joint)**
- **Direct Use**: Execute `activate_joint` directly if the target requires `output:activate_joint` and no prior processing steps are needed.
- **Dependency**: `activate_joint` is a standalone step and does not require other outputs unless specified by the target.

### 4. **Shape Joint (output:shape_joint)**
- **Required**: Execute `shape_joint` only if `output:activate_joint` is present (either from starting stock or prior processing).
- **Uncertainty**: If `output:treat_core` is in the starting stock, it is unclear whether it must be processed (via `treat_core`) before `shape_joint`. This remains unresolved.

### 5. **Assemble Unit (output:assemble_unit)**
- **Required**: Execute `assemble_unit` only if `form_core` and `activate_joint` are available. These are mandatory prerequisites for this step.
- **Dependency**: `assemble_unit` may also require `shape_joint` or other outputs, depending on the target’s acceptance rules. This is untested and unresolved.

### 6. **Calibrate Bench (output:calibrate_bench)**
- **Direct Use**: Execute `calibrate_bench` directly if the target requires `output:calibrate_bench` and no prior processing steps are needed.
- **Dependency**: This step is standalone and does not require other outputs unless specified by the target.

### 7. **Tune Unit (output:tune_unit)**
- **Required**: Execute `tune_unit` only if `assemble_unit` is available (from prior steps). This is a known dependency.
- **Uncertainty**: If `tune_unit` requires additional unobserved inputs (e.g., `calibrate_bench`), this remains unresolved.

### 8. **Package Unit (output:package_unit)**
- **Required**: Execute `package_unit` only if `assemble_unit` is available and the target requires this output.
- **Uncertainty**: Whether `package_unit` requires additional unobserved inputs (e.g., `tune_unit`) is unresolved.

### 9. **Deliver / Finish Work Order**
- **Submission**: Use `finish_work_order` if the target requires all outputs in its acceptance rule (e.g., `assemble_unit`, `tune_unit`, `package_unit`). Use `deliver` only if the product meets the acceptance criteria for delivery.
- **Failure Condition**: If any prerequisite is missing or a step is repeated, the workpiece is scrapped, and the order ends.

---

## Resolved Cases

- **Treat Core**: Directly usable when present in starting stock.
- **Form Core**: Required if `treat_core` is not available.
- **Activate Joint**: Standalone step when needed.
- **Shape Joint**: Requires `activate_joint` but may depend on `treat_core` in untested scenarios.
- **Assemble Unit**: Requires `form_core` and `activate_joint`.
- **Calibrate Bench**: Standalone when required.
- **Tune Unit**: Requires `assemble_unit`.
- **Package Unit**: Requires `assemble_unit`.
- **Submission**: Valid only when all target outputs are present.

---

## Unresolved Cases

1. **Shape Joint and Treat Core**: Whether `treat_core` must be processed (via `treat_core`) before `shape_joint` is unresolved.
2. **Assemble Unit Dependencies**: Whether `assemble_unit` requires additional outputs beyond `form_core` and `activate_joint` is untested.
3. **Tune Unit Dependencies**: Whether `tune_unit` requires unobserved inputs (e.g., `calibrate_bench`) remains unclear.
4. **Package Unit Dependencies**: Whether `package_unit` requires unobserved inputs (e.g., `tune_unit`) is unresolved.
5. **Product-Nova Requirements**: Whether all outputs in the acceptance rule (e.g., `assemble_unit`, `tune_unit`, `package_unit`) must be present for submission is unconfirmed.

---

## Notes

- **Single-Use Processing**: Repeating a completed operation or using a missing prerequisite permanently scraps the workpiece.
- **Work Units**: Use work units sparingly; failed attempts consume them without effect.
- **Inspection**: Always use `inspect` to verify outputs and prerequisites before proceeding.
- **Order Flexibility**: Independent legal operations may be reordered, but dependencies must be respected.
```