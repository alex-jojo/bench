

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules:**
1. **Dependency Resolution:**  
   - If a required output is already present in the starting stock, proceed directly to the final step (e.g., `finish_work_order` or `deliver`).  
   - If a required output is missing, identify and execute its prerequisite steps in the correct order. For example:  
     - `treat_core` → `form_core` → `assemble_unit` → `package_unit` → `deliver`.  
     - `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`.  

2. **Prerequisite Validation:**  
   - Use `inspect` to verify available outputs and ensure no missing prerequisites (e.g., `calibrate_bench` must precede `tune_unit`).  
   - Avoid executing steps with unmet dependencies (e.g., `form_core` fails if `treat_core` is absent).  

3. **Optimal Call Efficiency:**  
   - Minimize steps by leveraging pre-existing stock (e.g., `R02` skips `treat_core` if already present).  
   - Prioritize high-impact steps (e.g., `assemble_unit` often requires multiple pre-steps).  

4. **Submission Timing:**  
   - Submit only after all required outputs are achieved (e.g., `finish_work_order` after `assemble_unit` and `tune_unit`).  
   - Avoid premature submission (e.g., `R18` failed due to incomplete processing).  

**Unresolved Cases:**  
- **Ambiguous Dependencies:** Some workflows (e.g., `R10`) require fewer steps than others (e.g., `R05`), but the exact dependency tree for complex products like `product-luma` is not fully generalized.  
- **Tool Overlap:** Tools like `calibrate_bench` and `tune_unit` may have overlapping prerequisites, requiring further observation to resolve conflicts.  

**Applicability:**  
This skill applies to all work orders requiring sequential processing with predefined dependencies, ensuring minimal calls and avoiding irreversible failures.