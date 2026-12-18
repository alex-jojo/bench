---
name: dependency-w05-r11
description: |
  Skill: Formed Core Production Requirements with Treated Core Reuse
---

### Skill: Formed Core Production Requirements  
**Purpose**  
Produce `output:form_core` by integrating treated core preparation and calibration steps.

**When to Use**  
When a work order requires `output:form_core` after completing core treatment and calibration.

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` (from `shape_joint` and `calibrate_bench`).  
- Work units available for processing (`form_core` consumes 3 work units).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: form_core is needed | provides: treat_core]  
2. Execute `form_core` tool to generate `output:form_core` using `output:treat_core` and `output:shape_joint`.  
3. Perform `inspect` to confirm output availability and validate processing.  
4. Use `finish_work_order` to submit `output:form_core` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:form_core` is added to `available_outputs` after successful execution.  
- `finish_work_order` succeeds if `output:form_core` is the sole target.  

**Constraints / Guardrails**  
- Cannot be repeated; repeating scrapes the workpiece.  
- Requires 3 work units; insufficient units prevent processing.  
- Only valid for workflows targeting `output:form_core` directly or as a prerequisite.  

**Output**  
`output:form_core` produced via the `form_core` tool after core treatment and calibration.
