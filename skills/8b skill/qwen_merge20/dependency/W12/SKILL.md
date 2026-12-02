

```markdown
# Skill: W12 - Product/Local Order Execution with Conditional Prerequisites

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify starting_stock and determine available outputs.  
2. **Determine Target Type**:  
   - **Local Order**: Use `finish_work_order` directly if the target output is terminal (e.g., `treat_core`, `calibrate_bench`).  
   - **Product/Delivery Order**: Execute all required steps in sequence, ensuring all outputs in the acceptance rule are produced.  
3. **Follow Conditional Rules**: Execute steps based on prerequisites and target requirements.  
4. **Submit**: Use `finish_work_order` for local orders or `deliver` for product/delivery orders once all prerequisites are met.  

---

## Conditional Rules

### **1. Direct Output Production (No Dependencies)**  
- **If** the target is `output:treat_core` and `output:treat_core` is in starting_stock:  
  - Execute `treat_core` → `finish_work_order`.  
- **If** the target is `output:calibrate_bench` and `output:calibrate_bench` is in starting_stock:  
  - Execute `calibrate_bench` → `finish_work_order`.  
- **If** the target is `output:activate_joint` or `output:shape_joint` and no dependencies are required:  
  - Execute the tool directly → `finish_work_order`.  

### **2. Sequential Processing for Product/Delivery Orders**  
- **Required Order**:  
  1. `form_core` (requires `output:treat_core` from starting_stock)  
  2. `assemble_unit` (requires `form_core`, `activate_joint`, `treat_core`)  
  3. `shape_joint` (requires `activate_joint` from starting_stock)  
  4. `calibrate_bench` (requires `form_core`, `assemble_unit`)  
  5. `tune_unit` (requires `assemble_unit`, `calibrate_bench`)  
  6. `package_unit` (requires `assemble_unit`, `calibrate_bench`, `tune_unit`)  
  7. `deliver` (requires `package_unit` and all other acceptance outputs).  

### **3. Prerequisite Checks**  
- **Before `form_core`**: Ensure `output:treat_core` is available (starting_stock or processed).  
- **Before `assemble_unit`**: Ensure `form_core`, `activate_joint`, and `treat_core` are completed.  
- **Before `tune_unit`**: Ensure `assemble_unit`, `calibrate_bench`, and `shape_joint` are completed.  
- **Before `deliver`**: Ensure `package_unit` is completed and all acceptance outputs are available.  

### **4. Submission Rules**  
- **Local Orders**: Use `finish_work_order` only if the target output is the sole required deliverable.  
- **Product/Delivery Orders**: Use `deliver` only after `package_unit` and all acceptance outputs are produced.  

---

## Unresolved Cases

### **1. Dependency Conflicts**  
- **Uncertain**: Could `calibrate_bench` or `tune_unit` be prerequisites for `form_core` in other scenarios?  
- **Evidence**: This instance bypasses these steps, but the data does not confirm or refute their necessity for other targets.  

### **2. Alternative Sequences**  
- **Uncertain**: Could steps like `calibrate_bench` be reordered independently of `assemble_unit` or `tune_unit`?  
- **Evidence**: The observed trajectory adheres to a fixed sequence, but other valid orders may exist.  

### **3. Redundant Steps**  
- **Uncertain**: Is `activate_joint` functionally redundant if `shape_joint` is already present?  
- **Evidence**: The trajectory skips `activate_joint` in some cases, but its absence does not invalidate success.  

### **4. Packaging as Mandatory**  
- **Confirmed**: `package_unit` is required for delivery (observed rejection without it).  
- **Uncertain**: Are `tune_unit` or other steps also required for delivery in other contexts?  

---

## Applicability  
Valid for **W12** instance only.  
- **Local Orders**: Targets like `treat_core`, `calibrate_bench`, or `activate_joint` with no dependencies.  
- **Product/Delivery Orders**: Requires full sequence of `form_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver`.  
- **Generalization**: Not applicable to other instances with different starting_stock or acceptance rules.  

**Note**: This skill prioritizes the observed trajectory’s minimal steps and resolves conflicts via explicit conditions. Uncertainties are explicitly stated to avoid incorrect generalization.  
```