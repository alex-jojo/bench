

**Skill: Efficient Work Order Execution with Inspection and Submission**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required processing steps.  
2. **Process Required Outputs:** Execute necessary processing tools in sequence, ensuring all prerequisites are met (e.g., starting_stock or previously completed outputs).  
3. **Confirm Completion:** Re-inspect after processing to verify the required output is available.  
4. **Submit Correctly:** Use `finish_work_order` for local targets or `deliver` for product delivery, depending on the target specification.  

**Applicability:**  
- **Local Orders:** Use `finish_work_order` once the named output is produced.  
- **Product/ Delivery Orders:** Use `deliver` after all acceptance rules (outputs) are satisfied.  
- **Starting Stock:** Skip redundant steps if the required output is already present.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a processing step fails due to missing inputs (e.g., `form_core` without `treat_core`), the work order is scrapped.  
- **Multiple Outputs:** For targets requiring multiple outputs (e.g., `assemble_unit`), process dependencies in order (e.g., `treat_core` → `form_core` → `shape_joint` → `assemble_unit`).  

**Examples from Trajectories:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R04:** `inspect` → `shape_joint` → `inspect` → `finish_work_order`.  
- **R08:** `inspect` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  

**Key Constraints:**  
- Reuse available outputs (e.g., `activate_joint` from starting_stock).  
- Avoid redundant steps; scrap workpiece if prerequisites are missing.  
- Submit only when all acceptance rules are met (e.g., `deliver` for product delivery).