---
name: dependency-w07-r02
description: |
  Provisional Skill: Direct Core Formation with Pre-Treated Stock
---

### Provisional Skill: Direct Core Formation with Pre-Treated Stock  
**Purpose**  
Execute the `form_core` operation directly when `output:treat_core` is already available, bypassing intermediate steps.  

**When to Use**  
When the work order's target is `output:form_core` and `output:treat_core` is confirmed as available via inspection (e.g., from starting_stock or prior processing).  

**Inputs / Expected Context**  
- `output:treat_core` must be present in `available_outputs` (from starting_stock or prior processing).  
- No missing prerequisites for `form_core` execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `output:treat_core` is available | provides: direct tool execution]  
2. Validate `output:form_core` is added to `available_outputs` after execution.  

**Verification**  
Check that `output:form_core` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating `form_core` after completion scraps the workpiece.  
- Requires explicit confirmation that `output:treat_core` is available (e.g., via `inspect`).  

**Output**  
`output:form_core` is added to `available_outputs`, fulfilling the work order's target.
