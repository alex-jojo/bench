---
name: dependency-w08-r02
description: |
  Provisional Skill: Direct Tool Activation for Target Output
---

### Provisional Skill: Direct Tool Activation for Target Output  
**Supported Rules**:  
- If the target output (e.g., `output:form_core`) is explicitly required and its prerequisite input (e.g., `output:treat_core`) is already present in `starting_stock`, directly activate the tool producing the target output without intermediate steps.  
- After tool activation, inspect to confirm the output is available and the operation is recorded.  
- Submit using `finish_work_order` once the target output is confirmed, as it satisfies the local/product acceptance rule.  

**Applicability**:  
- Valid for work orders where the target output’s prerequisite is pre-satisfied in `starting_stock`.  
- Requires no additional processing steps (e.g., `treat_core` in this case).  

**Unresolved Cases**:  
- If the prerequisite input is absent, alternative steps (e.g., `treat_core`) may be necessary.  
- The tool’s success depends on the prerequisite being present; absence would invalidate this rule.  

**Observed Steps**:  
1. `inspect` confirms `output:treat_core` is available (starting_stock).  
2. `form_core` is executed directly, producing `output:form_core`.  
3. Post-activation `inspect` verifies `output:form_core` is available.  
4. `finish_work_order` submits the completed target output.  

**Evidence Rules Out**:  
- Repeating `form_core` or omitting `inspect` would scrap the workpiece (per tool constraints).  
- Using `deliver` instead of `finish_work_order` would fail, as the latter is explicitly tied to the target output.  

**Alternative Explanations**:  
- If `output:treat_core` were absent, the trajectory would require `treat_core` first.  
- Other tools (e.g., `assemble_unit`, `shape_joint`) might have different prerequisite dependencies.  

This skill is valid for this instance but does not generalize to cases where prerequisites are missing.
