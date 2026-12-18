---
name: dependency-w05-r15
description: |
  Provisional Skill: Calibrate Bench Prerequisite with Core Formation
---

### Provisional Skill: Calibrate Bench Prerequisite with Core Formation  
**Purpose**  
Ensure `form_core` is completed before attempting `calibrate_bench` by explicitly handling `treat_core` as a prerequisite.

**When to Use**  
When `calibrate_bench` is required but `form_core` is missing, and `treat_core` must be completed first.

**Inputs / Expected Context**  
- `output:treat_core` must be available or explicitly generated via reuse.  
- Work units available for processing (`form_core` consumes 1 work unit, `treat_core` consumes 2 work units).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: form_core not available | provides: treat_core]  
2. Execute `form_core` tool to generate `output:form_core`.  
3. Perform `inspect` to confirm `output:form_core` is available.  
4. Execute `calibrate_bench` tool to generate `output:calibrate_bench`.  
5. Use `finish_work_order` to submit `output:calibrate_bench` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:treat_core` and `output:form_core` are added to `available_outputs`.  
- `finish_work_order` succeeds if `output:calibrate_bench` is the sole target.  

**Constraints / Guardrails**  
- Requires 3 work units total (2 for `treat_core`, 1 for `form_core`).  
- Cannot be repeated; repeating scrapes the workpiece.  
- Only valid for workflows targeting `calibrate_bench` with missing `form_core`.
