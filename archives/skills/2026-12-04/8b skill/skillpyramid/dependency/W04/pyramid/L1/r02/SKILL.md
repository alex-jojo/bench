---
name: dependency-w04-r02
description: |
  Provisional Skill: Formed Core Production with Core Preparation Sequence
---

### Provisional Skill: Formed Core Production with Core Preparation Sequence  
**Supported Rules:**  
1. **Sequence Execution:** If the target output (`output:form_core`) is not present in the starting stock or intermediate steps, execute the `core-preparation-sequence` to prepare the core through treatment and formation.  
2. **Inspection Dependency:** Use `inspect` to confirm available outputs and validate completion of prior operations (e.g., `form_core` is listed as completed in `episode_completed_operations` after execution).  
3. **Submission Protocol:** For local orders requiring `output:form_core`, use `finish_work_order` as the submission tool once the target is achieved.  

**Observations Establish:**  
- The starting stock included `output:treat_core` but not `output:form_core`, necessitating the core preparation sequence.  
- The trajectory successfully produced `output:form_core` (confirmed by `inspect` after step 2) and submitted via `finish_work_order` (step 4).  
- The `form_core` tool does not explicitly require `output:treat_core` as an input, but the sequence ensures it is processed first.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The role of `output:treat_core` in the `form_core` process remains untested. It may or may not be a prerequisite.  
- **Alternative Paths:** Untested whether other tools (e.g., `tune_unit`, `assemble_unit`) could indirectly fulfill the target, though the evidence rules out such possibilities here.  

**Caveats:**  
- A single successful trajectory does not confirm `form_core` is always required for this target.  
- The `finish_work_order` submission tool is valid for this case but may vary across orders.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: output:form_core missing | provides: treated and formed core]  
2. Execute `inspect` to confirm `output:treat_core` and `output:form_core` are available in `available_outputs`.  
3. Proceed to subsequent steps (e.g., `activate_joint`, `shape_joint`, `assemble_unit`) using `output:form_core`.  
4. For local orders, use `finish_work_order` to submit the completed target.  

**Verification**  
- `inspect` confirms `output:treat_core` and `output:form_core` are present in `available_outputs`.  
- `episode_completed_operations` lists both `treat_core` and `form_core` as completed.  

**Constraints / Guardrails**  
- Cannot be interrupted or reordered; the sequence must complete fully.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.  

**Output**  
- `output:form_core` as the final product of the sequence, ready for use in joint activation, shaping, or assembly.
