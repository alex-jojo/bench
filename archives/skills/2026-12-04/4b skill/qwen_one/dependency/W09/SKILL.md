

**Skill: Sequential Processing with Prerequisite Checks**  
**Rules:**  
1. **Inspect First:** Begin each work order by inspecting available outputs and resources to identify existing prerequisites.  
2. **Direct Output Call:** If the required output is not already present, directly call the processing tool that produces it (e.g., `treat_core` for `output:treat_core`).  
3. **Reuse Available Outputs:** Use pre-existing outputs (e.g., `output:activate_joint` in R04) as inputs for subsequent steps.  
4. **Progressive Steps:** For product/delivery orders, follow a sequence of required steps (e.g., `form_core` → `assemble_unit` → `package_unit` → `deliver`) unless prerequisites are already met.  
5. **Avoid Redundancy:** Skip steps with missing prerequisites (e.g., R11 failed due to missing `form_core` inputs).  
6. **Final Submission:** Use `finish_work_order` or `deliver` only when all required outputs are confirmed in `available_outputs`.  

**Unresolved Cases:**  
- **Conflicting Prerequisites:** If multiple paths exist (e.g., `form_core` vs. `treat_core`), prioritize based on the target’s acceptance rules.  
- **Partial Success:** If intermediate steps fail (e.g., R18’s `publication_rejected`), retry with corrected sequences.  

**Example:**  
- **R01:** `treat_core` → `finish_work_order` (no prerequisites).  
- **R02:** `form_core` (since `treat_core` is pre-existing).  
- **R08:** `form_core` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver` (all steps required).  

**Key Insight:** Always validate prerequisites via `inspect` before processing, and sequence steps to minimize calls while respecting dependencies.