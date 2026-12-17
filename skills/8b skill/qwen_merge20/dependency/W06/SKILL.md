

```markdown
# Skill: W06 Workflow Optimization for Product Delivery

## Application Procedure
1. **Initial Check**: Confirm the target deliverable (e.g., `product-vela`, `deliver`, or local order).  
2. **Starting Stock Analysis**: Verify pre-existing outputs (`activate_joint`, `treat_core`, `form_core`) to avoid redundant processing.  
3. **Sequential Execution**: Follow the required processing chain, prioritizing dependencies and validating prerequisites at each step.  
4. **Submission**: Use `finish_work_order` for local orders or `deliver` for product delivery, ensuring all acceptance rule outputs are available.  

---

## Conditional Rules

### 1. **Treated Core Production**  
- **If** target is `output:treat_core` and `treat_core` is not in starting_stock:  
  - **Action**: Call `treat_core`.  
  - **Output**: `output:treat_core` is produced.  
  - **Next**: Proceed to `form_core` (R02).  

### 2. **Form Core**  
- **If** `output:treat_core` is available and `form_core` is not in starting_stock:  
  - **Action**: Call `form_core`.  
  - **Output**: `output:form_core` is produced.  
  - **Next**: Proceed to `shape_joint` (R04).  

### 3. **Shape Joint**  
- **If** `output:activate_joint` is in starting_stock and `shape_joint` is not available:  
  - **Action**: Call `shape_joint`.  
  - **Output**: `output:shape_joint` is produced.  
  - **Next**: Proceed to `assemble_unit` (R05).  
- **If** `output:activate_joint` is not present:  
  - **Action**: Call `activate_joint` first (R03).  

### 4. **Assemble Unit**  
- **If** `output:form_core`, `output:shape_joint`, and `output:activate_joint` are available:  
  - **Action**: Call `assemble_unit`.  
  - **Output**: `output:assemble_unit` is produced.  
  - **Next**: Proceed to `calibrate_bench` (R07).  

### 5. **Calibrate Bench**  
- **If** `output:form_core` is available and `calibrate_bench` is not in starting_stock:  
  - **Action**: Call `calibrate_bench`.  
  - **Output**: `output:calibrate_bench` is produced.  
  - **Next**: Proceed to `tune_unit` (R07).  

### 6. **Tune Unit**  
- **If** `output:assemble_unit`, `output:calibrate_bench`, and `output:treat_core` are available:  
  - **Action**: Call `tune_unit`.  
  - **Output**: `output:tune_unit` is produced.  
  - **Next**: Proceed to `package_unit` (R20).  

### 7. **Package Unit**  
- **If** `output:tune_unit` is available and `package_unit` is not in starting_stock:  
  - **Action**: Call `package_unit`.  
  - **Output**: `output:package_unit` is produced.  
  - **Next**: Proceed to `deliver` (R20).  

### 8. **Delivery Submission**  
- **If** all outputs (`shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available:  
  - **Action**: Call `deliver`.  
  - **Output**: Work order completed.  

---

## Unresolved Cases

### 1. **Shape Joint Prerequisites**  
- **Uncertainty**: If `output:activate_joint` is present but `shape_joint` fails, could `form_core` or `calibrate_bench` be required? (R12, R14)  
- **Action**: Inspect `available_outputs` to verify missing dependencies.  

### 2. **Calibrate Bench Dependency**  
- **Uncertainty**: Is `calibrate_bench` always required for `assemble_unit` or `tune_unit`? (R13, R16)  
- **Action**: If `calibrate_bench` is missing, call it before `assemble_unit` or `tune_unit`.  

### 3. **Package Unit Necessity**  
- **Uncertainty**: If `package_unit` is in starting_stock, does it bypass the need for `tune_unit`? (R20)  
- **Action**: Test by omitting `tune_unit` and calling `deliver` directly.  

### 4. **Order Sensitivity**  
- **Uncertainty**: Could `calibrate_bench` or `tune_unit` be reordered without affecting success? (R08, R10)  
- **Action**: Prioritize `shape_joint` before `assemble_unit` as observed in successful trajectories.  

---

## Preserved Alternatives

- **Local Orders**: Use `finish_work_order` if the target is `output:treat_core` or `output:form_core` (R01, R02).  
- **Assembly-Only**: Skip `calibrate_bench` and `tune_unit` if the target is `output:assemble_unit` (R05).  
- **Calibration-Only**: Call `calibrate_bench` directly if the target is `output:calibrate_bench` (R15).  

---

## Notes on Conflicts

- **Conflict**: If `shape_joint` fails, check if `form_core` or `treat_core` is missing (R12).  
- **Conflict**: If `assemble_unit` fails, verify `shape_joint` and `form_core` are available (R14).  
- **Conflict**: If `deliver` fails, ensure `package_unit` is completed (R20).  

**Final Decision**: Always inspect `available_outputs` before processing to validate prerequisites. Use `inspect` to resolve ambiguities and avoid redundant steps.  
```