---
name: dependency-w12-r11
description: |
  Form Core with Direct Tool Execution and Prerequisite Checks
---

### Form Core with Direct Tool Execution and Prerequisite Checks  
**Purpose**  
Produce `output:form_core` by first verifying prerequisites and then executing the tool directly when conditions are met.  

**When to Use**  
- When the target is `output:form_core` and prerequisites are confirmed via inspection.  
- When direct execution is valid after ensuring required inputs are available.  

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` (as observed in failures).  
- Prerequisites like `treat_core` or `assemble_unit` must be verified via inspection.  

**Workflow**  
1. **Inspect** the workpiece to confirm starting stock state and prerequisite availability.  
2. **Reuse** [reuse skill: direct-tool-execution | when: form_core is needed | provides: form_core output] to execute the tool directly if prerequisites are satisfied.  
3. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `output:form_core` is present via `inspect`.  
- Ensure prerequisites (e.g., `treat_core`, `assemble_unit`) were met before direct execution.  

**Constraints / Guardrails**  
- Only applicable when prerequisites are explicitly confirmed.  
- Cannot bypass unobserved dependencies (e.g., `calibrate_bench` or `tune_unit`).  
- Starting stock must satisfy all tool-specific input requirements.  

**Output**  
- `output:form_core` produced via direct tool execution.
