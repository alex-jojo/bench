

**Skill: Sequential Processing and Submission for Target Output**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and prerequisites.  
2. **Process Required Steps:** If the target output is not present, perform the necessary processing steps in the correct order, reusing available outputs where possible. Example: `treat_core` must precede `form_core`, which must precede `activate_joint`, etc.  
3. **Verify Output:** After processing, inspect again to confirm the target output is produced.  
4. **Submit When Ready:** Use `finish_work_order` for local/product targets or `deliver` for delivery orders once the target is met.  

**Applicability:**  
- **Success Cases:** Trajectories (R01–R09, R10–R14) succeeded by following the inspect-process-verify-submit sequence, reusing starting stock outputs.  
- **Failure Cases:** Trajectories (R11–R14) failed due to missing prerequisites (e.g., `form_core` required before `shape_joint`).  

**Unresolved Cases:**  
- **Order Ambiguity:** Some workflows (e.g., `treat_core` vs. `form_core`) may require contextual rules not explicitly defined.  
- **Submission Tool Choice:** `finish_work_order` vs. `deliver` depends on the target’s acceptance criteria.  

**Example Workflow:**  
- **Target:** `output:form_core`  
  1. `inspect` → no `form_core` available.  
  2. `treat_core` → produces `output:treat_core`.  
  3. `form_core` → produces `output:form_core`.  
  4. `inspect` → confirms `form_core` is available.  
  5. `finish_work_order` → submits the output.  

**Note:** Always prioritize reusing starting stock outputs and follow prerequisite dependencies to avoid irreversible failures.