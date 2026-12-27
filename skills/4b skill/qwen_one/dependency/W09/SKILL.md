

**Skill: Sequential Processing and Submission for Target Outputs**  
**Rules:**  
1. **Inspect First:** Begin by calling `inspect` to confirm available outputs and prerequisites.  
2. **Process Required Steps:** Execute the necessary processing tools in the order dictated by the target's acceptance rules. For example:  
   - For `output:treat_core`, call `treat_core`.  
   - For `output:form_core`, call `form_core` (if not already present).  
   - For product targets (e.g., `product-luma`), sequence steps like `form_core`, `assemble_unit`, `tune_unit`, etc., as per dependencies.  
3. **Verify Completion:** Call `inspect` again to confirm all required outputs are available.  
4. **Submit:** Use `finish_work_order` for local/product targets or `deliver` for delivery targets once all outputs are met.  

**Applicability:**  
- **Local/Product Orders:** Use `finish_work_order` after completing all required outputs.  
- **Delivery Orders:** Use `deliver` after ensuring all outputs in the acceptance rule are present.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a tool requires inputs not met (e.g., `form_core` without `treat_core`), the order fails.  
- **Incorrect Order:** Processing steps out of sequence (e.g., `tune_unit` before `assemble_unit`) may lead to rejection.  

**Examples from Trajectories:**  
- **R01:** `inspect → treat_core → inspect → finish_work_order` (success).  
- **R05:** `form_core → assemble_unit → inspect → finish_work_order` (success).  
- **R11:** Failed due to missing `form_core` prerequisite (voided).  

**Note:** Always prioritize inspecting before processing to ensure alignment with starting stock and acceptance rules.