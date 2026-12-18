---
name: dependency-w09-r11
description: |
  Ensure `form_core` is executed only after its prerequisite `treat_core` is completed via direct tool execution using the shared `direct-tool-execution` pattern.
---

### Skill: Form Core Requires Treat Core as a Prerequisite  
**Purpose**  
Ensure `form_core` is executed only after its prerequisite `treat_core` is completed via direct tool execution.  

**When to Use**  
- When `form_core` is required as a deliverable but `treat_core` has not been explicitly executed.  
- When the work order specifies `output:form_core` but lacks `treat_core` in the starting stock or prior steps.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for `treat_core`.  
- The target output `output:form_core` must be explicitly defined in the work order.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: treat_core prerequisites are met | provides: treat_core output]**  
   Execute `treat_core` via the shared direct-tool-execution pattern to fulfill its prerequisite.  
2. **Inspect** the workpiece to confirm `treat_core` is now available in `available_outputs`.  
3. **Execute `form_core`** to produce the target output.  
4. **Re-inspect** to verify `form_core` is completed.  
5. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm `output:treat_core` appears in `available_outputs` after step 1.  
- Ensure `output:form_core` is in `available_outputs` after step 3.  

**Constraints / Guardrails**  
- **Prerequisite Enforcement**: This skill assumes `treat_core` is a mandatory prerequisite for `form_core`.  
- **Tool-Specific**: Only valid for `form_core` and its direct execution.  
- **No Redundancy**: Avoid executing this skill if `treat_core` is already completed.  

**Output**  
- The target output `output:form_core` produced after completing `treat_core` and `form_core`.
