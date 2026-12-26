

**Skill: Sequential Processing with Inspection and Submission**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and required prerequisites.  
2. **Process Required Steps:** Execute processing tools in order, ensuring all inputs are available. If a prerequisite is missing, skip or resequence steps as needed.  
3. **Submit When Complete:** Use the appropriate submission tool (`finish_work_order` or `deliver`) once all required outputs are generated.  
4. **Avoid Redundancy:** Skip processing steps if the required output is already present in the starting stock or previously generated outputs.  

**Applicability:**  
- **Success Cases:** Trajectories like R01–R05, R07–R10 demonstrate that inspecting first, then processing in sequence, and submitting when outputs are met leads to success.  
- **Failure Cases:** Trajectories R11–R14 highlight errors from missing prerequisites (e.g., attempting `form_core` without `activate_joint`), emphasizing the need for inspection to validate inputs.  

**Unresolved Cases:**  
- **Reprocessing:** If a required output is already present (e.g., `treat_core` in R20), reprocessing it leads to failure. The skill must infer whether the output is already valid or requires additional steps.  
- **Optimal Sequencing:** Some trajectories (e.g., R05) require multiple steps (treat_core → form_core → activate_joint → ...), while others (e.g., R04) skip steps if prerequisites are already met. The skill must balance minimal steps with required outputs.  

**Example Workflow:**  
1. **Inspect** to confirm available outputs.  
2. **Process** required tools in order (e.g., `treat_core` → `form_core` → `assemble_unit`).  
3. **Inspect** again to verify outputs.  
4. **Submit** using `finish_work_order` or `deliver` when all acceptance criteria are met.  

This skill ensures minimal calls, avoids redundant processing, and adheres to the rules of reusing available outputs and handling prerequisites.