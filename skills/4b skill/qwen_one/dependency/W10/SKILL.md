

**Skill: Sequential Processing with Prerequisite Checks**  
**Rules:**  
1. **Inspect First:** Begin by inspecting the workpiece to identify available outputs and prerequisites.  
2. **Process Required Steps:** If the target output is not present, perform the necessary processing steps in order, ensuring all prerequisites are met (e.g., `form_core` before `assemble_unit`).  
3. **Confirm Completion:** After processing, re-inspect to verify the required output is available.  
4. **Submit Correctly:** Use `finish_work_order` for local/product targets or `deliver` for delivery orders when all required outputs are achieved.  

**Applicability:**  
- **Single-Output Targets:** Directly process the required step (e.g., `treat_core`, `shape_joint`).  
- **Multi-Step Products:** Process sequential steps (e.g., `form_core` → `assemble_unit` → `package_unit`) based on acceptance rules.  
- **Pre-existing Stock:** Skip steps whose inputs are already available in the starting stock.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a step’s prerequisite is missing, the order is scrapped (e.g., R11, R12).  
- **Conflicting Paths:** Multiple valid processing paths may exist, but trajectories follow a single optimal sequence.  

**Example:**  
For a target requiring `output:form_core`, start with `inspect`, then `form_core`, re-inspect, and submit via `finish_work_order`. If `output:form_core` is pre-existing, skip processing.  

**Counterexamples:**  
- **Invalid Order:** Attempting `shape_joint` without `activate_joint` (R11) results in failure.  
- **Incorrect Submission:** Submitting before all required outputs are achieved (R18, R19) leads to rejection.  

**Key Insight:**  
Always validate prerequisites via `inspect` and follow the target’s acceptance rules to ensure minimal calls and successful submission.