

# Markdown Skill: W04 Work Order Processing Guide

## Application Procedure
1. **Identify Deliverable Type**: Determine if the target is a *local order* (single output), *product order* (multiple outputs), or *delivery order* (full product).
2. **Check Starting Stock**: Verify available outputs from `starting_stock` (e.g., `treat_core`, `form_core`, `calibrate_bench`).
3. **Execute Required Steps**: Follow the sequence based on deliverable type and prerequisites.
4. **Submit**: Use `finish_work_order` for local/product orders or `deliver` for delivery orders after confirming all required outputs are available.

---

## Conditional Rules

### **Local Order (Single Output)**
- **Direct Processing**:  
  - If target is `output:calibrate_bench`, `output:activate_joint`, or `output:tune_unit`, execute the tool directly (no prerequisites).  
  - Use `finish_work_order` after confirming `available_outputs` includes the target.  
- **Pre-existing Stock**:  
  - If `output:calibrate_bench` is in starting_stock, use `tune_unit` directly (no additional steps).  
  - If `output:treat_core` is in starting_stock, use `form_core` directly.  
- **Exceptions**:  
  - `activate_joint` requires `shape_joint` completed (Rule R12).  
  - `shape_joint` requires `activate_joint` completed (Rule R13).  

### **Product Order (Multiple Outputs)**
- **Core & Joint Preparation**:  
  - Execute `treat_core` → `form_core` (no prerequisites if starting_stock includes `treat_core`).  
  - Execute `shape_joint` → `activate_joint` (no prerequisites if `shape_joint` is completed).  
- **Assembly & Tuning**:  
  - `assemble_unit` requires `form_core`, `treat_core`, and `calibrate_bench` (Rule R14).  
  - `tune_unit` requires `assemble_unit` and `treat_core` (Rule R15).  
- **Packaging & Delivery**:  
  - `package_unit` requires `assemble_unit` and `tune_unit` (Rule R16).  
  - `deliver` requires `package_unit` and all pre-existing outputs (Rule R20).  

### **Delivery Order**
- **Full Workflow**:  
  1. `treat_core` → `form_core` (starting_stock)  
  2. `shape_joint` → `activate_joint`  
  3. `assemble_unit` (requires `form_core`, `treat_core`, `calibrate_bench`)  
  4. `tune_unit` (requires `assemble_unit` and `treat_core`)  
  5. `package_unit` (requires `assemble_unit` and `tune_unit`)  
  6. `deliver` (requires all outputs from steps 1–5)  

---

## Unresolved Cases

1. **Prerequisite Ambiguity**:  
   - `form_core` may require unobserved inputs (e.g., `shape_joint` or `treat_core`) in other scenarios (Rule R11).  
   - `assemble_unit` may depend on `shape_joint` or `tune_unit` in untested configurations (Rule R14).  

2. **Order Flexibility**:  
   - Could `tune_unit` or `package_unit` be reordered without breaking dependencies? (Rule R16/R20).  
   - Could `calibrate_bench` or `package_unit` be optional in some workflows? (Rule R19).  

3. **Tool Dependencies**:  
   - `shape_joint` may require `activate_joint` or other unlisted prerequisites (Rule R13).  
   - `package_unit` may require `tune_unit` or `assemble_unit` in unconfirmed cases (Rule R17).  

4. **Resource Constraints**:  
   - Work units/calls may limit step execution (e.g., `treat_core` requires 1 work unit, but insufficient units may block steps).  

---

## Preserved Alternatives

- **Direct Paths**:  
  - `treat_core` → `form_core` (Rule R02).  
  - `calibrate_bench` → `tune_unit` (Rule R07).  
- **Sequential Paths**:  
  - `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `package_unit` → `deliver` (Rule R08/R20).  
- **Local Orders**:  
  - `calibrate_bench` → `finish_work_order` (Rule R06).  
  - `activate_joint` → `finish_work_order` (Rule R03).  

---

## Key Notes
- **Reusability**: Reuse outputs from starting_stock and completed steps (e.g., `calibrate_bench`, `treat_core`).  
- **Submission Validity**:  
  - `finish_work_order` requires all outputs in the target’s acceptance rule.  
  - `deliver` requires all outputs in the product’s acceptance rule (e.g., `package_unit`).  
- **Error Handling**:  
  - Failed steps (e.g., `missing_processing_prerequisite`) indicate missing prerequisites.  
  - Repeating completed steps scraps the workpiece (Rule R01/R04).  

This skill applies to the observed conditions in W04. Adjustments may be needed for new instances with different starting stocks or acceptance rules.