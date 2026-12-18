---
name: dependency-w09-r05
description: |
  Core Formation and Assembly for Product-Luma with Direct Tool Execution
---

### Core Formation and Assembly for Product-Luma  
**Purpose**  
Execute core formation and assembly for product-luma using direct tool execution for prerequisite steps, ensuring minimal calls while maintaining workflow integrity.  

**When to Use**  
- For product-luma targets requiring a formed core and assembly.  
- When prerequisites for `form_core` are confirmed via inspection.  

**Inputs / Expected Context**  
- Starting stock includes `treat_core` (unused here) and other required materials.  
- `inspect` confirms prerequisites for `form_core` are met.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: output:form_core]  
2. Run `assemble_unit` to produce `output:assemble_unit` using the formed core.  
3. Submit the product via `finish_work_order` for acceptance.  

**Verification**  
- Confirm `output:form_core` is in `available_outputs` after direct execution.  
- Validate `assemble_unit` completes successfully with no missing prerequisites.  

**Constraints / Guardrails**  
- **Prerequisite Validation**: Requires prior inspection to confirm `form_core` prerequisites.  
- **No Redundancy**: Avoid executing without inspection to prevent `missing_processing_prerequisite`.  
- **Tool-Specific**: Only applies to `form_core` in this workflow.  
- **Shared Execution**: Delegates tool execution to `direct-tool-execution` for atomic operation reuse.  

**Output**  
- Final assembled product ready for submission via `finish_work_order`.
