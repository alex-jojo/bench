

```markdown
# Skill: Comprehensive Work Order Execution for Product/Local Orders

## Application Procedure
1. **Initial Inspection**: Use `inspect` to determine starting_stock and available_outputs.  
2. **Target Identification**: Determine if the work order is for a **local order** (single output) or **product delivery** (multiple outputs).  
3. **Prerequisite Validation**: Check for required inputs for each tool (e.g., `calibrate_bench` requires `activate_joint` and `shape_joint` for `form_core`).  
4. **Sequential Execution**: Follow the validated sequence of tools, ensuring prerequisites are met before executing each step.  
5. **Submission**: Use `finish_work_order` for local orders or `deliver` for product delivery once all required outputs are available.  

---

## Conditional Rules

### **Direct Processing (No Prerequisites)**
- **If** the target is **`output:treat_core`** and `treat_core` is in starting_stock:  
  - Execute `treat_core` directly. Submit via `finish_work_order`.  
- **If** the target is **`output:activate_joint`** and `activate_joint` is in starting_stock:  
  - Execute `activate_joint` directly. Submit via `finish_work_order`.  

### **Core Formation and Assembly**
- **If** the target requires **`form_core`** and `treat_core` is present in starting_stock:  
  - Execute `form_core` directly.  
  - If `assemble_unit` is required, execute `assemble_unit` after `form_core`.  
- **If** the target requires **`assemble_unit`** and `form_core` is not in starting_stock:  
  - Execute `form_core` first, then `assemble_unit`.  

### **Joint Processing**
- **If** `output:activate_joint` is in starting_stock:  
  - Execute `shape_joint` directly to produce `output:shape_joint`.  
- **If** `output:shape_joint` is required and `activate_joint` is missing:  
  - Execute `activate_joint` first, then `shape_joint`.  

### **Calibration and Tuning**
- **If** `calibrate_bench` is required for `tune_unit`:  
  - Execute `calibrate_bench` before `tune_unit`.  
- **If** `tune_unit` fails due to missing prerequisites:  
  - Ensure `calibrate_bench` and `assemble_unit` are completed.  

### **Product Delivery Workflow**
- **If** the target is **product delivery** (requires all outputs in acceptance rule):  
  1. Execute `form_core` (if not in starting_stock).  
  2. Execute `shape_joint` (if `activate_joint` is in starting_stock).  
  3. Execute `assemble_unit` after `form_core`.  
  4. Execute `calibrate_bench` before `tune_unit`.  
  5. Execute `tune_unit` after `calibrate_bench`.  
  6. Execute `package_unit` before `deliver`.  
  7. Submit via `deliver` once all outputs (form_core, assemble_unit, calibrate_bench, tune_unit, package_unit) are available.  

### **Local Order Workflow**
- **If** the target is a **local order** (single output):  
  - Execute the required tool directly (e.g., `treat_core`, `form_core`, `activate_joint`).  
  - Submit via `finish_work_order` after confirming the output is available.  

---

## Unresolved Cases

### **Dependency Conflicts**
- **`form_core` vs. `treat_core`**:  
  - If `treat_core` is in starting_stock, `form_core` may still be required for product-luma acceptance (observed in R05).  
  - No evidence confirms if `form_core` is always mandatory.  

### **Calibration Order**  
- **`calibrate_bench` precedence**:  
  - Must precede `tune_unit` and other steps (R14), but its prerequisites (e.g., `form_core`, `assemble_unit`) are untested.  

### **Packaging Requirement**  
- **`package_unit` for delivery**:  
  - Required before `deliver` (R20), but its exact prerequisites (e.g., `tune_unit`) are unconfirmed.  

### **Assembly Prerequisites**  
- **`assemble_unit` failure**:  
  - May require `form_core` and `shape_joint` (R13), but this is not universally confirmed.  

### **Tool Failure Scenarios**  
- **Repeated tool use**:  
  - Repeating a completed operation scraps the workpiece (R01).  
  - No evidence resolves whether this applies to all tools.  

---

## Notes
- **Generalization**: Rules apply to the observed instance. Do not assume universal applicability.  
- **Submission Tools**: Use `deliver` for product orders; use `finish_work_order` for local orders.  
- **Resource Management**: Monitor work units; failed steps cost 1 call but do not consume work units.  
- **Inspection**: Always verify available_outputs and episode_completed_operations before proceeding.  
```