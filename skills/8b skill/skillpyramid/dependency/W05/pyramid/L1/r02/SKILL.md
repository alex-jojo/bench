---
name: dependency-w05-r02
description: |
  Provisional Skill: Direct Core Formation with Pre-Treated Core
---

### Provisional Skill: Direct Core Formation with Pre-Treated Core  
**Purpose**  
Produce `output:form_core` by directly executing the core-forming step after ensuring `output:treat_core` is available through reuse.  

**When to Use**  
When `output:treat_core` is required as a prerequisite for `output:form_core`.  

**Inputs / Expected Context**  
- Work units available for processing (`form_core` consumes 1 work unit).  
- No explicit `output:treat_core` in starting_stock; this skill ensures its generation via reuse.  

**Workflow**  
1. [reuse skill: treat-core-formation | when: treat_core not present | provides: treat_core]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Perform `inspect` to confirm output availability and validate processing.  
4. Use `finish_work_order` to submit `output:form_core` as the local target.  

**Verification**  
- `inspect` confirms `output:form_core` is added to `available_outputs`.  
- `finish_work_order` succeeds if `output:form_core` is the sole target.  

**Constraints / Guardrails**  
- Cannot be repeated; repeating scrapes the workpiece.  
- Requires 1 work unit; insufficient units prevent processing.  
- Only valid for workflows targeting `output:form_core` directly or as a prerequisite.  

**Output**  
`output:form_core` produced via the `form_core` tool.
