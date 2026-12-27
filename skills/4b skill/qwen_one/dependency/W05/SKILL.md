

**Skill: Efficient Processing and Submission for Work Orders**  
**Rules and Applicability:**  
1. **Inspect First:** Begin with `inspect` to assess available outputs and required steps, leveraging starting stock for skipped prerequisites.  
2. **Process in Order:** Perform required processing steps sequentially, ensuring all prerequisites are met (e.g., `treat_core` before `form_core`, `activate_joint` before `shape_joint`).  
3. **Reuse Outputs:** Reuse available outputs from starting stock or prior steps to minimize calls.  
4. **Submit When Ready:** Use `finish_work_order` or `deliver` once all required outputs (e.g., `output:treat_core`, `output:assemble_unit`) are achieved.  
5. **Handle Prerequisites:** If a step lacks required inputs, the order fails (e.g., `form_core` without `treat_core` leads to `candidate_void`).  

**Unresolved Cases:**  
- **Starting Stock Variability:** Some work orders begin with pre-existing outputs (e.g., `output:activate_joint`), allowing direct processing (e.g., `shape_joint`).  
- **Product Delivery:** Complex orders (e.g., `product-vela`) require multiple steps (e.g., `treat_core`, `form_core`, `assemble_unit`, `package_unit`, `deliver`).  
- **Failure Scenarios:** Missing prerequisites (e.g., `form_core` without `treat_core`) or invalid submissions (e.g., `publication_rejected`) require re-evaluation of steps.  

**Example Workflow:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R05:** `treat_core` → `form_core` → `shape_joint` → `assemble_unit` → `finish_work_order`.  
- **R08:** `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  

**Key Insight:**  
Always prioritize `inspect` to infer prerequisites and sequence steps. Avoid redundant operations; submit only when all acceptance rules are satisfied.