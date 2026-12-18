

# Skill: W11 Work Order Execution Guide  
**Application Procedure**  
1. **Identify Target Output**: Determine the deliverable (e.g., `output:treat_core`, `product-orion`, or `delivered`).  
2. **Check Starting Stock**: Verify which outputs are pre-existing (e.g., `treat_core`, `activate_joint`).  
3. **Process Required Steps**: Execute tools in dependency order, ensuring prerequisites are met.  
4. **Inspect**: Confirm outputs are available via `inspect` before submission.  
5. **Submit**: Use `finish_work_order` for local orders or `deliver` for product/delivery orders.  

---

## **Conditional Rules**  
### **1. Direct Output Production**  
- **If** the target is `output:treat_core` and `treat_core` is in starting_stock:  
  - **Do**: Use `treat_core` directly.  
  - **Submit**: Use `finish_work_order`.  
- **If** the target is `output:form_core` and `treat_core` is in starting_stock:  
  - **Do**: Use `form_core` directly.  
  - **Submit**: Use `finish_work_order`.  
- **If** the target is `output:activate_joint` and no prior steps are needed:  
  - **Do**: Use `activate_joint` directly.  
  - **Submit**: Use `finish_work_order`.  

### **2. Sequential Processing for Complex Outputs**  
- **If** the target requires `output:assemble_unit`:  
  - **Do**:  
    1. Process `form_core` (requires `treat_core` from starting_stock).  
    2. Process `assemble_unit` (requires `form_core` and `activate_joint`).  
  - **Submit**: Use `finish_work_order`.  
- **If** the target requires `output:calibrate_bench`:  
  - **Do**:  
    1. Process `activate_joint` (if not in starting_stock).  
    2. Process `shape_joint` (requires `activate_joint`).  
    3. Process `calibrate_bench` (requires `shape_joint`).  
  - **Submit**: Use `finish_work_order`.  
- **If** the target requires `output:tune_unit`:  
  - **Do**:  
    1. Process `treat_core` (if not in starting_stock).  
    2. Process `form_core` (requires `treat_core`).  
    3. Process `assemble_unit` (requires `form_core` and `activate_joint`).  
    4. Process `shape_joint` (requires `activate_joint`).  
    5. Process `tune_unit` (requires `assemble_unit`, `shape_joint`, `form_core`, `treat_core`, and `activate_joint`).  
  - **Submit**: Use `finish_work_order`.  

### **3. Product Delivery Workflow**  
- **If** the target is `delivered` (product order):  
  - **Do**:  
    1. Process `treat_core` (if not in starting_stock).  
    2. Process `form_core` (requires `treat_core`).  
    3. Process `assemble_unit` (requires `form_core` and `activate_joint`).  
    4. Process `shape_joint` (requires `activate_joint`).  
    5. Process `calibrate_bench` (requires `shape_joint`).  
    6. Process `tune_unit` (requires `assemble_unit`, `shape_joint`, `form_core`, `treat_core`, and `activate_joint`).  
    7. Process `package_unit` (requires `tune_unit` and `assemble_unit`).  
  - **Submit**: Use `deliver`.  

### **4. Submission Rules**  
- **Local Orders**: Use `finish_work_order` if the target is a single output (e.g., `output:activate_joint`, `output:treat_core`).  
- **Product/Delivery Orders**: Use `deliver` only if all acceptance rule outputs are present (e.g., `package_unit`, `tune_unit`, `assemble_unit`).  
- **Inspection**: Always perform `inspect` before submission to confirm outputs are available.  

---

## **Unresolved Cases**  
1. **Dependency Variability**:  
   - If `treat_core` is in starting_stock, `form_core` may still be required in some workflows (e.g., if `form_core` is a prerequisite for downstream steps not observed here).  
   - `calibrate_bench` may require additional steps (e.g., `treat_core` or `assemble_unit`) in other contexts.  

2. **Tool Redundancy**:  
   - `form_core` may be unnecessary if `treat_core` is present, but its inclusion in some trajectories suggests it could be a rule-specific exception.  

3. **Submission Exceptions**:  
   - `deliver` may require explicit `inspect` before submission, but this is not enforced in all cases.  
   - Missing `package_unit` invalidates delivery, but other unobserved outputs (e.g., `tune_unit`) could also cause rejection.  

---

## **Key Constraints**  
- **No Repeats**: Reusing a completed tool (e.g., `treat_core` after it’s already in starting_stock) scraps the workpiece.  
- **Resource Limits**: Use `inspect` to track work units and avoid exhaustion.  
- **Order Sensitivity**: Steps like `calibrate_bench` and `tune_unit` must follow specific sequences; reordering may fail.  

---  

This skill is derived from observed trajectories and does not generalize to all possible configurations. Always verify prerequisites and avoid redundant steps.