

# Skill: **Product-Luma Assembly and Delivery Workflow**  
**Instance: W03**  
**Application Procedure**:  
1. **Initial Inspection**: Use `inspect` to confirm available outputs and starting_stock.  
2. **Core Preparation**:  
   - If `output:treat_core` is not in starting_stock, execute `treat_core` → `form_core`.  
   - If `output:form_core` is already present, skip `treat_core`.  
3. **Joint Activation**:  
   - If `output:activate_joint` is not in starting_stock, execute `activate_joint` → `shape_joint`.  
   - If `output:shape_joint` is already present, skip `activate_joint`.  
4. **Assembly and Tuning**:  
   - Execute `assemble_unit` (requires `form_core` and `shape_joint`).  
   - Execute `tune_unit` (requires `assemble_unit` and `treat_core`).  
5. **Packaging**:  
   - Execute `package_unit` (requires `assemble_unit` and `tune_unit`).  
6. **Submission**:  
   - Use `deliver` only after `package_unit` is completed.  
   - If submission fails, recheck prerequisites (e.g., missing outputs).  

---

### **Conditional Rules**  
1. **Core Formation**:  
   - `form_core` requires `treat_core` (R11).  
   - If `treat_core` is in starting_stock, skip `treat_core` (R02).  

2. **Joint Processing**:  
   - `shape_joint` requires `activate_joint` (R12).  
   - If `activate_joint` is in starting_stock, skip `activate_joint` (R09).  

3. **Assembly Dependency**:  
   - `assemble_unit` requires `form_core` and `shape_joint` (R13, R14).  
   - If either is missing, fail with `missing_processing_prerequisite`.  

4. **Tuning and Packaging**:  
   - `tune_unit` requires `assemble_unit` and `treat_core` (R15).  
   - `package_unit` requires `assemble_unit` (R16) and `tune_unit` (R17).  
   - `deliver` requires `package_unit` (R20).  

5. **Submission**:  
   - Submit via `finish_work_order` only if all required outputs (e.g., `assemble_unit`, `package_unit`) are completed.  
   - Inspection is optional but recommended to verify prerequisites (R01, R18).  

---

### **Unresolved Cases**  
1. **Calibration Role**:  
   - `calibrate_bench` is in starting_stock but not explicitly required for product-luma. Its necessity remains untested (R09, R19).  

2. **Inspection Necessity**:  
   - Whether `inspect` is mandatory before submission is unresolved (R01, R18).  

3. **Alternative Sequences**:  
   - Could `form_core` precede `treat_core`? Evidence does not confirm exclusivity (R05, R19).  
   - Could `tune_unit` or `package_unit` be optional? Terminal failures suggest they are required (R15, R20).  

4. **Prerequisite Overlaps**:  
   - Whether `assemble_unit` implicitly requires `tune_unit` or other steps (R15, R17).  

---

### **Key Constraints**  
- **Single-Use Processing**: Repeating steps or skipping prerequisites permanently scraps the workpiece (R01, R11).  
- **Resource Efficiency**: Minimize calls by reusing outputs (e.g., `form_core` → `assemble_unit`).  
- **Submission Validity**: Only submit when all acceptance rule outputs are completed (R18, R20).  

**Note**: This skill assumes the target is **product-luma**. For delivery orders, ensure `package_unit` is completed before `deliver`. For local orders, use `finish_work_order` with the required output.