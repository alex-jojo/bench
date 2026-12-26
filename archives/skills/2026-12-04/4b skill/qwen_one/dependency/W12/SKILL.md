

**Skill: Process Required Outputs in Order, Reuse Existing Resources, and Submit When Ready**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required steps.  
2. **Process Required Output:** If the target output is not already present, process it using the appropriate tool. For products requiring multiple steps (e.g., `product-orion`), process intermediate outputs in the order they appear in successful trajectories (e.g., `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`).  
3. **Reuse Existing Outputs:** Use available outputs from starting stock or prior steps to avoid redundant processing.  
4. **Submit When Ready:** Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all required outputs are present.  

**Applicability:**  
- Apply directly to work orders with single-output targets (e.g., `treat_core`, `form_core`).  
- For multi-step products (e.g., `product-orion`), follow the sequence of steps observed in successful trajectories.  

**Unresolved Cases:**  
- If a required output depends on a missing prerequisite (e.g., `form_core` without `treat_core`), the order of processing must be strictly followed to avoid failure.  
- Conflicting rules (e.g., multiple valid paths to a target) require prioritizing the sequence observed in successful trajectories.  

**Examples:**  
- **R01:** `treat_core` → `finish_work_order`.  
- **R05:** `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order`.  
- **R02:** `form_core` → `finish_work_order`.  

**Note:** Always inspect after processing to confirm outputs and avoid irreversible failures.