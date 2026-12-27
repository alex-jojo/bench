

**Skill: Sequential Processing with Inspection and Submission**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required prerequisites.  
2. **Order-Dependent Processing:** Perform processing steps in the correct sequence, reusing available outputs where possible. For example:  
   - For `output:treat_core`, process `treat_core` directly.  
   - For `product-orion`, sequence: `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`.  
3. **Submit When Ready:** Use `finish_work_order` for local targets or `deliver` for product delivery once all required outputs are generated.  
4. **Handle Prerequisites:** If a step fails due to missing prerequisites (e.g., `form_core` without `treat_core`), the work order is scrapped.  

**Unresolved Cases:**  
- **Reordering Independence:** Some steps (e.g., `calibrate_bench` vs. `tune_unit`) may be reordered if independent, but successful trajectories follow a fixed sequence for product targets.  
- **Publication Rejection:** If submission fails (e.g., `publication_rejected`), the work order ends without scrapping, but the task is marked as unsuccessful.  

**Examples from Trajectories:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R05:** `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order`.  
- **R08:** `form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.  

**Key Insight:**  
Success requires strict adherence to processing order for complex targets (e.g., `product-orion`) and immediate inspection to validate prerequisites. Independent steps may be reordered, but critical sequences (e.g., core → joint → assembly) must be preserved.