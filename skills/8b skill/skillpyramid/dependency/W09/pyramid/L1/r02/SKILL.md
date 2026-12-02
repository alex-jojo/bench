---
name: dependency-w09-r02
description: |
  Form Core After Ensuring Treated Core Availability
---

### Form Core After Ensuring Treated Core Availability  
**Purpose**  
Produce `output:form_core` only after confirming `output:treat_core` is available, either from starting stock or via a dedicated treatment operation.  

**When to Use**  
- When `output:form_core` is required and `output:treat_core` is a prerequisite.  
- When `output:treat_core` must be explicitly generated before proceeding.  

**Inputs / Expected Context**  
- Starting stock may or may not include `output:treat_core`.  
- If missing, the `treat-core-operation` skill must be invoked to generate it.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: treat_core is not available | provides: treat_core]  
2. Apply `form_core` tool to produce `output:form_core`.  
3. Verify output availability via inspection.  

**Verification**  
- Confirm `output:form_core` is in `available_outputs` after execution.  
- Ensure the operation is recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `form_core` after success scraps the workpiece.  
- `treat_core` generation is optional but required if not present in starting stock.  

**Output**  
- `output:form_core` produced by the core-forming station.
