

**Skill: Process and Submit Work Orders by Sequential Prerequisite Fulfillment**  

**Rules:**  
1. **Inspect First:** Begin with `inspect` to identify available outputs and required prerequisites.  
2. **Order-Dependent Processing:** Perform processing steps in the correct sequence, reusing existing outputs where possible. For example:  
   - **Core Processing:** `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit`.  
   - **Product Delivery:** Ensure all core and joint outputs are completed before packaging and submission.  
3. **Submit When Ready:** Use `finish_work_order` for local targets or `deliver` for product delivery once all required outputs are achieved.  
4. **Handle Starting Stock:** If prerequisites are already present (e.g., `treat_core` or `form_core`), skip redundant steps.  
5. **Avoid Missing Prerequisites:** Failing to complete a step due to missing inputs (e.g., `form_core` without `treat_core`) results in failure.  

**Unresolved Cases:**  
- **Independent Operations:** Some steps (e.g., `calibrate_bench`) may be reordered if not dependent on other outputs.  
- **Counterexamples:** Trajectories like R11 and R12 failed due to missing prerequisites, highlighting the need to strictly follow dependency chains.  

**Example Workflow:**  
- **R03 (Activated Joint):**  
  1. `treat_core` → `form_core` → `activate_joint` → `finish_work_order`.  
- **R08 (Product Delivery):**  
  1. `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  

**Key Insight:**  
Success depends on adhering to the required output sequence and reusing available resources. Failing to complete prerequisites or misordering steps leads to rejection or failure.