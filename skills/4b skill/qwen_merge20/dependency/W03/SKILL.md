

```markdown
# Skill: Work Order Execution for Benchmark Instance W03

## Application Procedure
1. **Start with available outputs** from `starting_stock` and process required operations in sequence.
2. **Check target requirements** to determine which outputs are needed for submission.
3. **Execute operations** in the order specified by the target's acceptance rules, reusing available outputs.
4. **Inspect** after critical steps to confirm outputs and validate processing.
5. **Submit** via `finish_work_order` or `deliver` only when all required outputs are present and no prerequisites are missing.

---

## Conditional Rules

### 1. **Target: `output:treat_core`**
- **Required Operation**: `treat_core` must be explicitly called to generate `output:treat_core`.  
- **Precondition**: No other operation produces this output.  
- **Exception**: If `output:treat_core` is already in `starting_stock`, it is not required to call `treat_core`.

### 2. **Target: `output:form_core`**
- **Required Operation**: `form_core` must be called if `output:treat_core` is available in `starting_stock`.  
- **Precondition**: `treat_core` must be present in `available_outputs` before `form_core` is executed.  
- **Exception**: If `output:form_core` is already in `starting_stock`, it is not required to call `form_core`.

### 3. **Target: `output:activate_joint`**
- **Required Operation**: `activate_joint` must be called directly to generate `output:activate_joint`.  
- **Precondition**: No other operation produces this output.  
- **Exception**: If `output:activate_joint` is already in `starting_stock`, it is not required to call `activate_joint`.

### 4. **Target: `output:shape_joint`**
- **Required Operation**: `shape_joint` must be called after `inspect` confirms `output:activate_joint` is available.  
- **Precondition**: `output:activate_joint` must be present in `available_outputs`.  
- **Exception**: If `output:shape_joint` is already in `starting_stock`, it is not required to call `shape_joint`.

### 5. **Target: `output:assemble_unit`**
- **Required Operation**: `assemble_unit` must be called after `form_core`, `treat_core`, and `shape_joint` are completed.  
- **Precondition**: All required inputs (`form_core`, `treat_core`, `shape_joint`) must be present in `available_outputs`.  
- **Exception**: If `assemble_unit` is already in `starting_stock`, it is not required to call `assemble_unit`.

### 6. **Target: `output:package_unit`**
- **Required Operation**: `package_unit` must be called after `assemble_unit` is completed.  
- **Precondition**: `assemble_unit` must be present in `available_outputs`.  
- **Exception**: If `package_unit` is already in `starting_stock`, it is not required to call `package_unit`.

### 7. **Target: `output:calibrate_bench`**
- **Required Operation**: `calibrate_bench` must be called directly to generate `output:calibrate_bench`.  
- **Precondition**: No other operation produces this output.  
- **Exception**: If `output:calibrate_bench` is already in `starting_stock`, it is not required to call `calibrate_bench`.

### 8. **Target: `output:tune_unit`**
- **Required Operation**: `tune_unit` must be called after `calibrate_bench` is completed.  
- **Precondition**: `output:calibrate_bench` must be present in `available_outputs`.  
- **Exception**: If `tune_unit` is already in `starting_stock`, it is not required to call `tune_unit`.

---

## Unresolved Cases

1. **Alternative Paths for `form_core` or `treat_core`**:  
   - Whether other operations (e.g., `form_core` or `treat_core`) can indirectly produce `output:form_core` or `output:treat_core` via unobserved dependencies remains untested.

2. **Order of `treat_core` and `form_core`**:  
   - The trajectory does not confirm whether reversing the order of `treat_core` and `form_core` would still produce the required outputs for `product-luma`.

3. **Prerequisites for `assemble_unit`**:  
   - The acceptance rules for `assemble_unit` may require additional outputs (e.g., `output:activate_joint`, `output:calibrate_bench`) not explicitly listed in the trajectory.

4. **Inspection Requirements**:  
   - The submission of `finish_work_order` or `deliver` may depend on an `inspect` step confirming product qualification, as observed in R20. The trajectory does not explicitly include this step in all cases.

5. **Missing Prerequisites in Failed Cases**:  
   - In instances where `form_core`, `assemble_unit`, or `package_unit` failed (e.g., R11, R13, R14), the exact missing input is unclear and unobserved.

---

## Key Notes
- **Single-Use Processing**: Repeating completed operations or missing prerequisites permanently scraps the workpiece.  
- **Inspection**: Always use `inspect` to verify outputs and operations before submission.  
- **Submission Rules**: `finish_work_order` or `deliver` is valid only if all required outputs in the target's acceptance rule are present.  
- **Starting Stock**: Reuse `starting_stock` outputs where applicable to minimize calls and work units.
```