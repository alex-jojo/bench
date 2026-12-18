---
name: dependency-w09-r02
description: |
  Form Core Directly from Treated Core using Direct Tool Execution
---

### Provisional Skill: Form Core Directly from Treated Core  
**Purpose**  
Delegate core-forming when treated_core is available via direct tool execution.  

**When to Use**  
- When **treated_core** is confirmed in starting_stock or available_outputs.  
- When **output:form_core** is the target deliverable without requiring intermediate steps.  

**Inputs / Expected Context**  
- **treated_core** must be present in starting_stock or confirmed via inspection.  
- The work order must explicitly require **output:form_core** as the final output.  

**Workflow**  
1. **Inspect** to verify **treated_core** is available.  
2. [reuse skill: direct-tool-execution | when: treated_core is available | provides: form_core execution]  
3. **Re-inspect** to confirm **output:form_core** is produced.  
4. **Submit** via **finish_work_order** for local targets.  

**Verification**  
- Confirm **output:form_core** appears in available_outputs after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: Only valid when **treated_core** is confirmed via inspection.  
- **No Redundancy**: Avoid execution if prerequisites are unverified.  
- **Tool-Specific**: Only applies to **form_core** when **treated_core** is available.  

**Output**  
- **output:form_core** produced directly by the tool, ready for reuse or submission.
