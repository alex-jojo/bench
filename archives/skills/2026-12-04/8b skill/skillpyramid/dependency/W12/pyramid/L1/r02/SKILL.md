---
name: dependency-w12-r02
description: |
  Form core directly from treated stock using a reusable direct tool execution pattern
---

### Skill: Form Core Directly from Treated Stock  
**Purpose**  
Produce `output:form_core` by reusing the `direct-tool-execution` skill to execute the `form_core` tool directly from pre-existing treated stock.  

**When to Use**  
- When `output:treat_core` is already present in starting stock.  
- For local targets requiring only core formation without additional processing.  

**Inputs / Expected Context**  
- Starting stock must include `output:treat_core`.  
- No intermediate calibration or assembly steps required.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: tool execution | provides: direct output]  
2. Inspect to confirm `output:form_core` is available.  
3. Submit using `finish_work_order` for local targets.  

**Verification**  
- Confirm `output:form_core` is present via inspection.  
- Ensure no prerequisites (e.g., calibration) were executed.  

**Constraints / Guardrails**  
- Only applicable when `output:treat_core` is pre-existing.  
- Cannot be used if intermediate steps (e.g., assembly) are required.  

**Output**  
- `output:form_core` produced directly from starting stock.
