

# W03 Skill: Comprehensive Processing and Submission for Product-Luma and Delivery  

## Application Procedure  
1. **Inspect Initial Stock**: Use `inspect` to confirm starting_stock and identify pre-existing outputs (e.g., `treat_core`, `calibrate_bench`).  
2. **Process Core and Joint Outputs**:  
   - If `treat_core` is missing, run `treat_core` → `form_core` (requires `treat_core`).  
   - If `activate_joint` is missing, run `activate_joint` → `shape_joint` (requires `activate_joint`).  
3. **Assemble Unit**: Run `assemble_unit` after `form_core` and `shape_joint` are complete.  
4. **Tune and Package**: Run `tune_unit` (requires `assemble_unit`) → `package_unit` (requires `tune_unit` and `assemble_unit`).  
5. **Submit**:  
   - For **product-luma**: Use `finish_work_order` after completing all core/joint/assembly steps.  
   - For **delivery**: Use `deliver` after `package_unit` is complete.  

---

## Conditional Rules  

### 1. **Core Treatment and Formation**  
- **If** `treat_core` is not in starting_stock:  
  - Run `treat_core` → `form_core`.  
- **If** `treat_core` is in starting_stock:  
  - Skip `treat_core` and run `form_core` directly.  
- **Failure**: If `form_core` is attempted without `treat_core`, it permanently scraps the workpiece.  

### 2. **Joint Activation and Shaping**  
- **If** `activate_joint` is not in starting_stock:  
  - Run `activate_joint` → `shape_joint`.  
- **If** `activate_joint` is in starting_stock:  
  - Skip `activate_joint` and run `shape_joint` directly.  
- **Failure**: If `shape_joint` is attempted without `activate_joint`, it permanently scraps the workpiece.  

### 3. **Assembly Unit**  
- **Requires**: `form_core` and `shape_joint` must be completed.  
- **Failure**: If `assemble_unit` is attempted without these, it permanently scraps the workpiece.  

### 4. **Tune Unit**  
- **Requires**: `assemble_unit` must be completed.  
- **Failure**: If `tune_unit` is attempted without `assemble_unit`, it permanently scraps the workpiece.  

### 5. **Package Unit**  
- **Requires**: `tune_unit` and `assemble_unit` must be completed.  
- **Failure**: If `package_unit` is attempted without these, it permanently scraps the workpiece.  

### 6. **Submission**  
- **Product-Luma**: Use `finish_work_order` after `form_core`, `shape_joint`, and `assemble_unit` are complete.  
- **Delivery**: Use `deliver` after `package_unit` is complete.  
- **Inspection**: If submission fails, use `inspect` to verify missing outputs (e.g., `assemble_unit`, `package_unit`).  

---

## Unresolved Cases  

### 1. **Inspection Necessity**  
- **Uncertain**: Whether `inspect` is mandatory before submission.  
  - **Evidence**: Some trajectories succeed without it (e.g., direct `treat_core` → `finish_work_order`).  
  - **Risk**: Skipping `inspect` may lead to submission of incomplete outputs (e.g., missing `assemble_unit`).  

### 2. **Calibrate Bench Dependency**  
- **Uncertain**: Whether `calibrate_bench` is required for product-luma or delivery.  
  - **Evidence**: Some trajectories include it in starting_stock but do not use it.  
  - **Risk**: Omitting it may violate implicit acceptance rules.  

### 3. **Order of Operations**  
- **Uncertain**: Whether steps like `form_core` → `treat_core` or `treat_core` → `form_core` are valid.  
  - **Evidence**: One trajectory succeeds with `treat_core` → `form_core`, but others may vary.  

### 4. **Optional Steps**  
- **Uncertain**: Whether steps like `tune_unit` or `package_unit` are optional for product-luma.  
  - **Evidence**: One trajectory fails due to missing `assemble_unit` and `package_unit`.  
  - **Risk**: Omitting them may cause rejection.  

---

## Key Constraints  
- **Single-Use Processing**: Repeating a completed operation (e.g., `form_core`) permanently scraps the workpiece.  
- **Resource Limits**: Work units are consumed per action; insufficient units may prevent processing.  
- **Prerequisite Failures**: Missing inputs (e.g., `treat_core` for `form_core`) cause irreversible failures.  

---

## Example Valid Sequences  
1. **Direct Treated Core Submission**:  
   - `treat_core` → `finish_work_order` (if `treat_core` is the sole target).  
2. **Product-Luma**:  
   - `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `finish_work_order`.  
3. **Delivery**:  
   - `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  

---

## Notes  
- **Starting Stock**: Always inspect to leverage pre-existing outputs (e.g., `calibrate_bench`, `treat_core`).  
- **Submission Tools**: Use `finish_work_order` for local orders; use `deliver` for product delivery.  
- **Error Handling**: If a step fails, use `inspect` to identify missing prerequisites (e.g., `assemble_unit`, `package_unit`).  

This skill balances explicit dependencies, conditional execution, and unresolved uncertainties while ensuring minimal calls and compliance with task rules.