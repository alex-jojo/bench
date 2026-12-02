

**Skill:**  
For each work order, **inspect** to identify available outputs and prerequisites, then perform processing steps in sequence to achieve the required output, reusing available resources. Submit using `finish_work_order` or `deliver` once all acceptance criteria are met.  

**Rules:**  
1. **Inspect First:** Always start with `inspect` to confirm available outputs and prerequisites.  
2. **Order-Dependent Processing:** Execute steps in the correct sequence (e.g., `form_core` → `activate_joint` → `shape_joint` for product-luma) to meet acceptance rules.  
3. **Reuse Inputs:** Use pre-existing outputs (e.g., `treat_core` from starting stock) to minimize calls.  
4. **Submit When Ready:** Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all required outputs are produced.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a step requires an unmet input (e.g., `assemble_unit` without `calibrate_bench`), the order fails.  
- **Publication Rejections:** Some submissions (e.g., R18, R19) fail due to incomplete acceptance criteria, requiring additional steps.  

**Examples:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R05:** `inspect` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`.  
- **R08:** `inspect` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  

This skill ensures minimal calls by leveraging available resources and adhering to processing order, while handling exceptions like missing inputs or rejections.