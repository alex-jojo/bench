

**Skill:**  
**Processing Workflow for Target Output**  
1. **Inspect** to confirm available outputs and required processing steps.  
2. **Execute processing steps** in order, reusing available outputs where possible. Each step requires all prerequisites from the target's acceptance rules.  
3. **Submit** using `finish_work_order` for local/product targets or `deliver` for delivery targets once all required outputs are achieved.  
4. **Fail if** a step’s prerequisite is missing (e.g., missing `form_core` in R11) or if submission fails (e.g., publication rejection in R18).  

**Rules:**  
- **Prerequisite Check:** All inputs for a processing tool must be available. Missing prerequisites cause failure.  
- **Reuse:** Available outputs from starting stock or prior steps are reused.  
- **Submission:** Use `finish_work_order` for product/local targets, `deliver` for delivery targets.  
- **Order:** Steps must follow the target’s acceptance rules (e.g., `form_core` before `assemble_unit`).  

**Unresolved Cases:**  
- **Ambiguity in Prerequisites:** Some trajectories (e.g., R18) fail due to publication rejection, indicating acceptance rules may require additional steps not explicitly listed.  
- **Independent Operations:** Tools like `inspect` or `calibrate_bench` may be reordered if they do not depend on other steps.  

**Example:**  
- For `output:form_core` (R02), inspect → `form_core` → inspect → `finish_work_order`.  
- For `product-nova` (R05), inspect → `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit` → `finish_work_order`.  

This skill ensures minimal calls by leveraging available outputs and adhering to target-specific rules.