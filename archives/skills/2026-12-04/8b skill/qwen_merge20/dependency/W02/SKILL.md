

# Skill: W02 Work Order Execution Guide  
**Application Procedure**:  
1. **Identify Target Output**: Determine if the task is a local order (e.g., `finish_work_order`), product order (e.g., `product-luma`, `product-nova`), or delivery order (e.g., `deliver`).  
2. **Check Starting Stock**: Use `inspect` to confirm available outputs and prerequisites.  
3. **Direct Production**: For standalone outputs (e.g., `treat_core`, `activate_joint`, `calibrate_bench`), invoke the tool directly if prerequisites are met (e.g., `treat_core` is in starting_stock).  
4. **Sequential Dependencies**: For product orders, follow the dependency chain:  
   - **Core Preparation**: `treat_core` (starting_stock) → `form_core` (requires `treat_core` and `shape_joint`).  
   - **Joint Processing**: `activate_joint` (starting_stock) → `shape_joint` (requires `activate_joint`).  
   - **Assembly Chain**: `calibrate_bench` → `assemble_unit` (requires `form_core`, `shape_joint`, `calibrate_bench`).  
   - **Final Steps**: `tune_unit` (requires `assemble_unit`, `form_core`, `shape_joint`, `calibrate_bench`).  
5. **Submission**:  
   - Use `finish_work_order` for local/product orders (ensure all required outputs are present).  
   - Use `deliver` for delivery orders (ensure `package_unit` is completed).  
6. **Validation**: Inspect outputs before critical steps (e.g., `assemble_unit`, `tune_unit`, `deliver`) to avoid missing prerequisites.  

---

### **Conditional Rules**  
- **Rule 1**: Directly invoke `treat_core` if it is in starting_stock (no prerequisites).  
- **Rule 2**: `form_core` requires `treat_core` (starting_stock) and `shape_joint` (produced via `activate_joint` → `shape_joint`).  
- **Rule 3**: `shape_joint` requires `activate_joint` (starting_stock).  
- **Rule 4**: `assemble_unit` requires `form_core`, `shape_joint`, and `calibrate_bench` (must be completed in sequence).  
- **Rule 5**: `tune_unit` requires `assemble_unit`, `form_core`, `shape_joint`, and `calibrate_bench`.  
- **Rule 6**: `deliver` requires `package_unit` (must be completed before submission).  
- **Rule 7**: Always use `finish_work_order` for product-local targets (e.g., `product-luma`, `product-nova`).  
- **Rule 8**: If `assemble_unit` fails, check for missing `form_core` or `calibrate_bench`.  
- **Rule 9**: If `tune_unit` fails, verify `assemble_unit`, `form_core`, `shape_joint`, and `calibrate_bench` are present.  

---

### **Unresolved Cases**  
1. **Dependency Ambiguity**:  
   - Could `form_core` require `calibrate_bench` in other configurations?  
   - Is `package_unit` strictly required for all delivery orders, or are there exceptions?  
2. **Order Flexibility**:  
   - Could `calibrate_bench` be reordered relative to `assemble_unit` without failure?  
   - Is `tune_unit` optional for some product orders?  
3. **Prerequisite Overlaps**:  
   - Does `treat_core` (starting_stock) implicitly satisfy `form_core` prerequisites, or is explicit processing required?  
   - Are `tune_unit` or `package_unit` required for `product-nova` or `product-luma` in all cases?  
4. **Resource Constraints**:  
   - Could insufficient work units (e.g., <1) prevent tool execution, even with prerequisites met?  

---

### **Preserved Alternatives**  
- **Direct Production**: If `treat_core` or `activate_joint` is in starting_stock, skip intermediate steps.  
- **Sequential Flexibility**: While `form_core → shape_joint → calibrate_bench → assemble_unit` is optimal, alternative orderings may work if dependencies are met.  
- **Submission Variance**: `deliver` requires `package_unit`, but `finish_work_order` may accept partial outputs for local/product orders.  

---

### **Error Handling**  
- **Missing Prerequisite**: If a step fails (e.g., `assemble_unit`), backtrack to ensure all required outputs (e.g., `form_core`, `calibrate_bench`) are present.  
- **Premature Submission**: Never submit via `finish_work_order` or `deliver` unless all required outputs are confirmed via `inspect`.  
- **Resource Exhaustion**: If work units fall below 1, avoid non-critical steps (e.g., `tune_unit`, `package_unit`) to preserve resources.  

--- 

This skill balances explicit rules (e.g., direct production, dependency chains) with unresolved cases, ensuring adaptability to the W02 instance while avoiding overgeneralization.