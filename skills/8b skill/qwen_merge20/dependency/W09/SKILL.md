

```markdown
# Skill: W09 Work Order Execution Protocol

## Application Procedure
1. **Initial Inspection**: Use `inspect` to verify starting_stock and available_outputs.  
2. **Prerequisite Validation**: Confirm all required inputs for each tool are present (see conditional rules).  
3. **Sequential Processing**: Execute tools in order of dependencies, reusing available outputs.  
4. **Final Submission**: Use `finish_work_order` for local targets or `deliver` for product/delivery orders after meeting all acceptance rules.

---

## Conditional Rules

### 1. **Direct Treated Core Production**  
- **Rule**: If `output:treat_core` is in starting_stock and no downstream dependencies are required, apply `treat_core` directly.  
- **Precedence**: Overrides other rules if the target is explicitly `output:treat_core` and no intermediate steps are mandated.  
- **Exception**: Fails if `form_core` or `shape_joint` are required by the target's acceptance rule.

### 2. **Form Core Dependency**  
- **Rule**: `form_core` requires `output:treat_core` as a prerequisite.  
- **Evidence**: Failure in R11 confirms missing `treat_core` causes `form_core` to fail.  
- **Exception**: If `treat_core` is not in starting_stock, process it first.

### 3. **Shape Joint Requirements**  
- **Rule**: `shape_joint` requires `output:form_core` and `output:treat_core` (from starting_stock).  
- **Exception**: R12 shows failure when these prerequisites are missing, even if `assemble_unit` is available.

### 4. **Assembly Prerequisites**  
- **Rule**: `assemble_unit` requires `form_core` and `treat_core`.  
- **Exception**: R13 confirms failure when `form_core` is missing, despite other outputs being present.

### 5. **Tune Unit Dependency**  
- **Rule**: `tune_unit` requires `assemble_unit` as a prerequisite.  
- **Exception**: R15 shows failure when `assemble_unit` is unprocessed, even if other steps are complete.

### 6. **Package Unit Dependency**  
- **Rule**: `package_unit` requires `tune_unit` as a prerequisite.  
- **Exception**: R17 confirms failure when `tune_unit` is missing, even if other steps are complete.

### 7. **Product-Vela Workflow**  
- **Rule**: Requires `form_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence.  
- **Exception**: R19 shows submission failure when `tune_unit` is missing.

### 8. **Product-Luma Workflow**  
- **Rule**: Requires `form_core`, `assemble_unit`, and `calibrate_bench` before submission.  
- **Exception**: R18 shows rejection when `assemble_unit` is unprocessed.

### 9. **Delivery Acceptance**  
- **Rule**: Requires all outputs in the acceptance rule (e.g., `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).  
- **Exception**: R20 confirms failure when `package_unit` is missing.

---

## Unresolved Cases

### 1. **Calibrate Bench Prerequisites**  
- **Uncertainty**: Whether `shape_joint` or `tune_unit` is required for `calibrate_bench` (R14).  
- **Evidence**: R14 failure rules out missing `shape_joint` or `tune_unit` as the cause.

### 2. **Shape Joint Hidden Dependencies**  
- **Uncertainty**: Whether `calibrate_bench` or `tune_unit` is required for `shape_joint` (R12).  
- **Evidence**: R12 failure rules out missing `form_core`, `treat_core`, and `assemble_unit`.

### 3. **Tune Unit Alternative Dependencies**  
- **Uncertainty**: Whether `calibrate_bench` or `package_unit` is required for `tune_unit` (R16).  
- **Evidence**: R16 failure rules out missing `assemble_unit` as the cause.

### 4. **Product-Vela Optional Steps**  
- **Uncertainty**: Whether `tune_unit` is strictly required for `product-vela` (R19).  
- **Evidence**: R19 rejection confirms `tune_unit` is mandatory.

---

## Output Requirements

- **Local Orders**: Use `finish_work_order` after completing the target output.  
- **Product/Delivery Orders**: Ensure all outputs in the acceptance rule are available before submitting via `deliver`.  
- **Reuse Supplies**: Always prioritize using outputs from starting_stock or previously completed steps.

---

## Notes

- **Work Unit Constraints**: Monitor `work_units_spent` to avoid irreversible failures.  
- **Inspection Overhead**: Use `inspect` after critical steps (e.g., `form_core`, `assemble_unit`) to validate progress.  
- **Tool Order**: Some steps (e.g., `calibrate_bench` before `assemble_unit`) are instance-specific and must be followed.  
- **Instance-Specific Rules**: This skill is tailored to W09; other instances may have different dependencies.
```