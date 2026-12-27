

**Skill: Sequential Processing with Prerequisite Checks**  
**Applicable Rules:**  
1. **Inspect First:** Begin with an `inspect` to confirm available outputs and required inputs.  
2. **Process in Order:** Perform processing steps sequentially, ensuring all prerequisites (e.g., existing outputs) are met.  
3. **Confirm Outputs:** Inspect after each processing step to verify the output is available.  
4. **Submit When Ready:** Use `finish_work_order` (or `deliver` for delivery orders) once all required outputs are achieved.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a step depends on an output not yet generated (e.g., `form_core` without `treat_core`), the order fails.  
- **Product Orders:** For multi-output targets (e.g., `product-nova`), all required steps must be completed in sequence, using intermediate outputs.  

**Examples from Trajectories:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R05:** `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`.  
- **R10:** All steps (treat_core, form_core, activate_joint, shape_joint, calibrate_bench, assemble_unit, tune_unit) completed in order.  

**Counterexamples:**  
- **R11:** Failed to `form_core` without first `calibrate_bench`.  
- **R13:** Tried `assemble_unit` before required `calibrate_bench` and `treat_core`.  

**Key Insight:**  
Always validate prerequisites via `inspect` and process steps in the correct order, reusing available outputs. For product orders, ensure all required intermediate steps are completed sequentially.