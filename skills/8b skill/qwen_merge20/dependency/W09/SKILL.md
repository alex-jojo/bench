

```markdown
# Skill: W09 Work Order Execution Protocol

## Application Procedure
1. **Initial Inspection**: Begin by inspecting starting_stock to identify pre-existing outputs and available tools.  
2. **Sequential Processing**: Execute tools in the required order based on dependencies, reusing pre-existing outputs where applicable.  
3. **Validation Checks**: After each step, inspect to confirm outputs are available before proceeding.  
4. **Submission**: Use `finish_work_order` for local targets or `deliver` for product delivery, ensuring all acceptance rule outputs are completed.

---

## Conditional Rules

### 1. **Direct Treated Core Production**  
- **If** the target is `output:treat_core` and `starting_stock` contains it, skip processing and submit via `finish_work_order`.  
- **Else**, execute `treat_core` to produce `output:treat_core`.  
- **Exception**: If `form_core` or `shape_joint` are required by the acceptance rule, this rule does not apply.

### 2. **Core Formation Dependency**  
- **If** `output:treat_core` is present in starting_stock or previously produced, execute `form_core` to produce `output:form_core`.  
- **Else**, fail due to missing prerequisite.  
- **Note**: This rule is instance-specific; other orders may require additional steps.

### 3. **Joint Activation and Shaping**  
- **If** `output:activate_joint` is in starting_stock, skip `activate_joint` and proceed to `shape_joint`.  
- **Else**, execute `activate_joint` first, then `shape_joint`.  
- **Exception**: If `calibrate_bench` is required by the acceptance rule, this sequence may need adjustment.

### 4. **Assembly Prerequisites**  
- **If** `output:form_core` and `output:assemble_unit` are available, execute `assemble_unit`.  
- **Else**, fail due to missing prerequisites.  
- **Note**: `assemble_unit` must precede `tune_unit` (per R15).

### 5. **Calibration Requirement**  
- **If** `output:calibrate_bench` is not in starting_stock, execute `calibrate_bench` before `assemble_unit` or `tune_unit`.  
- **Exception**: If `shape_joint` or `tune_unit` are required, calibration may be optional (per R14).

### 6. **Tuning Dependency**  
- **If** `output:assemble_unit` is available, execute `tune_unit` to produce `output:tune_unit`.  
- **Else**, fail due to missing prerequisite.  
- **Note**: `tune_unit` must precede `package_unit` (per R17).

### 7. **Packaging Final Step**  
- **If** `output:tune_unit` is available, execute `package_unit` to produce `output:package_unit`.  
- **Else**, fail due to missing prerequisite.  
- **Exception**: If delivery acceptance rules omit `package_unit`, this step may be optional (per R20).

### 8. **Submission Tool Selection**  
- **Use `finish_work_order`** if the target is a local order or if the acceptance rule does not require `deliver`.  
- **Use `deliver`** if the target is a product delivery and all acceptance rule outputs (e.g., `package_unit`) are completed.  
- **Exception**: If `inspect` confirms incomplete outputs, submission must be deferred.

---

## Unresolved Cases

### 1. **Calibration Prerequisites**  
- The exact prerequisites for `calibrate_bench` are unclear (per R14). It may require `shape_joint` or `tune_unit` in other contexts.

### 2. **Tune Unit Dependencies**  
- `tune_unit` may require additional inputs beyond `assemble_unit` (per R16), but this is untested.

### 3. **Package Unit Optional Status**  
- While `package_unit` is required for delivery in this instance (per R20), its necessity for other product types remains uncertain.

### 4. **Tool Redundancy**  
- The role of `inspect` in verifying intermediate steps (e.g., `form_core`) is untested in some workflows (per R09).

---

## Evidence-Based Exceptions

- **R01**: `treat_core` alone suffices for direct output if no dependencies are required.  
- **R02**: Reusing `treat_core` from starting_stock avoids redundant processing.  
- **R05**: `treat_core` is not required for product-luma, but this may vary by target.  
- **R11**: `form_core` fails without `treat_core`, confirming its prerequisite status.  
- **R13**: `assemble_unit` requires `form_core` and `treat_core`, not `calibrate_bench` or `shape_joint`.  
- **R15**: `tune_unit` fails without `assemble_unit`, confirming its prerequisite.  
- **R20**: `deliver` fails without `package_unit`, confirming its necessity for delivery.

---

## Resolved Conflicts

- **Conflict**: `finish_work_order` vs `deliver`  
  - **Resolution**: Use `finish_work_order` for local targets; `deliver` is required for product delivery with all acceptance rule outputs (e.g., `package_unit`).  

- **Conflict**: Direct vs sequential processing  
  - **Resolution**: Direct processing (e.g., `treat_core`) is valid if no dependencies are required; sequential processing is mandatory for complex targets (e.g., `product-vela`).  

- **Conflict**: Tool redundancy (e.g., `inspect`)  
  - **Resolution**: `inspect` is required to validate prerequisites in this instance but may be optional in others (per R09).

---

## Final Notes

- Always inspect to confirm prerequisites before executing tools.  
- Reuse pre-existing outputs from starting_stock to minimize processing steps.  
- Submission is conditional on meeting all acceptance rule outputs for the target.  
- This skill is instance-specific; generalizations may not apply to other work orders.
```