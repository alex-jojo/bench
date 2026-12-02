---
name: dependency-w07-r18
description: |
  Provisional Skill: Packaging-Station Output Dependency with Direct Tool Execution
---

### Provisional Skill: Packaging-Station Output Dependency with Direct Tool Execution

**Purpose**  
Address packaging-station output dependency when prior steps are completed but final execution fails due to untested prerequisites.  

**When to Use**  
When `package_unit` requires prior outputs from `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and `calibrate_bench`, but fails due to unobserved dependencies.  

**Inputs / Expected Context**  
- `available_outputs` contains `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and `calibrate_bench`.  
- Sufficient work units (≥1) for tool execution.  
- No explicit prerequisite for `package_unit` in the workflow.  

**Workflow**  
1. Confirm prerequisites via `inspect` (e.g., `form_core` and `calibrate_bench` are present).  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: direct tool execution]  
3. Attempt `package_unit` execution. If failed, re-evaluate untested dependencies (e.g., `tune_unit`).  

**Verification**  
Check if `output:package_unit` appears in `available_outputs` after execution. If missing, investigate unlisted prerequisites.  

**Constraints / Guardrails**  
- Processing is single-use; repeating steps scraps the workpiece.  
- Assumes `package_unit` requires no additional steps beyond listed prerequisites.  

**Output**  
`output:package_unit` if prerequisites are met; otherwise, unresolved dependency alert.
