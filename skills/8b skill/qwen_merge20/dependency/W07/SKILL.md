

# Skill: Integrated Workflow for Product/Local Order Completion  
**Application Procedure**:  
1. **Initial Inspection**: Use `inspect` to verify starting_stock and identify available outputs.  
2. **Target Identification**: Determine the required deliverable (e.g., `product-nova`, `calibrate_bench`, or `deliver`).  
3. **Sequential Processing**: Execute tools in the following order, ensuring prerequisites are met:  
   - **Core Preparation**:  
     - If `treat_core` is in starting_stock, skip it (R01).  
     - If `treat_core` is missing, use `treat_core` (R01).  
     - Use `form_core` directly if `treat_core` is present (R02).  
   - **Joint Activation/Shape**:  
     - Use `activate_joint` directly if no prerequisites (R03).  
     - Use `shape_joint` if `activate_joint` is present (R04).  
   - **Assembly**:  
     - Require `form_core`, `treat_core`, `activate_joint`, and `shape_joint` (R05).  
     - If `assemble_unit` fails, check for missing `calibrate_bench` (R14).  
   - **Calibration**:  
     - Use `calibrate_bench` after `assemble_unit` (R15).  
   - **Tuning**:  
     - Use `tune_unit` after `assemble_unit` and `calibrate_bench` (R16).  
   - **Packaging**:  
     - Use `package_unit` after `calibrate_bench` (R17).  
   - **Submission**:  
     - Use `finish_work_order` for product/local targets (R07).  
     - Use `deliver` for delivery orders (R20).  
4. **Final Verification**: Confirm all outputs in the target’s acceptance rule are completed (R20).  

---

### **Conditional Rules**  
- **Direct Output Production**:  
  - If `treat_core` is in starting_stock, skip it (R01).  
  - If `activate_joint` is in starting_stock, use `shape_joint` directly (R04).  
- **Core Formation**:  
  - `form_core` requires `treat_core` (R02).  
- **Assembly Prerequisites**:  
  - `assemble_unit` requires `form_core`, `treat_core`, `activate_joint`, and `shape_joint` (R05).  
  - If `assemble_unit` fails, check for missing `calibrate_bench` (R14).  
- **Calibration Dependency**:  
  - `calibrate_bench` requires `assemble_unit` (R15).  
- **Tuning Prerequisites**:  
  - `tune_unit` requires `assemble_unit` and `calibrate_bench` (R16).  
- **Packaging Requirement**:  
  - `package_unit` requires `calibrate_bench` (R17).  
- **Submission**:  
  - `finish_work_order` for product/local targets (R07).  
  - `deliver` for delivery orders (R20).  

---

### **Unresolved Cases**  
1. **Conflicting Dependencies**:  
   - `assemble_unit` may require `calibrate_bench` in some cases (R14) but not others (R05).  
   - `shape_joint` may require `calibrate_bench` or `activate_joint` (R12).  
2. **Redundant Steps**:  
   - `treat_core` is optional in some workflows (R08) but required in others (R05).  
   - `calibrate_bench` is critical for `package_unit` (R17) but not explicitly required for `assemble_unit` (R05).  
3. **Order Flexibility**:  
   - Reordering steps like `tune_unit` before `calibrate_bench` may be valid if acceptance rules permit (R10).  
4. **Hidden Prerequisites**:  
   - `form_core` may require additional inputs beyond `treat_core` and `shape_joint` (R11).  
   - `package_unit` may require unobserved steps (e.g., `tune_unit`) (R18).  

---

### **Preserved Alternatives**  
- **Local Orders**: Use `finish_work_order` after completing all required outputs (R07).  
- **Delivery Orders**: Ensure `package_unit` is completed before `deliver` (R20).  
- **Product Nova**: Include `assemble_unit`, `tune_unit`, and `calibrate_bench` (R07).  

---

### **Notes**  
- A failed step (e.g., `missing_processing_prerequisite`) indicates a missing prerequisite, not a tool error (R13).  
- Reuse outputs from starting_stock or prior steps to minimize calls (R02).  
- Avoid repeating completed operations, as it scraps the workpiece (R05).  

This skill synthesizes all supported rules, prioritizes direct steps where prerequisites are met, and acknowledges unresolved dependencies for future validation.