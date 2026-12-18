---
name: dependency-w05-r17
description: |
  Calibration as a Prerequisite for Tuning with Core Formation
---

### Provisional Skill: Calibration as a Prerequisite for Tuning with Core Formation  
**Purpose**  
Ensure `calibrate_bench` is executed before `tune_unit` to satisfy the prerequisite for producing the tuning-station output, while reusing atomic core formation steps.

**When to Use**  
When a work order requires `tune_unit` as a deliverable and includes `output:treat_core` from prior workflows.

**Inputs / Expected Context**  
- Starting stock must include `output:treat_core` (via [reuse skill: treat-core-formation | when: core formation | provides: treated core]).  
- Work units available for processing (`calibrate_bench` consumes 1 work unit, `tune_unit` consumes 2 work units).  

**Workflow**  
1. [reuse skill: treat-core-formation | when: core formation | provides: treated core] (if `output:treat_core` is not already available).  
2. Execute `calibrate_bench` tool to generate `output:calibrate_bench`.  
3. Perform `inspect` to confirm `output:calibrate_bench` is added to `available_outputs`.  
4. Execute `tune_unit` tool to generate `output:tune_unit`.  
5. Perform `inspect` to confirm `output:tune_unit` is added to `available_outputs`.  
6. Use `finish_work_order` to submit `output:tune_unit` if no further steps are required.  

**Verification**  
- `inspect` confirms `output:calibrate_bench` and `output:tune_unit` are added to `available_outputs`.  
- `finish_work_order` succeeds if `output:tune_unit` is the sole target.  

**Constraints / Guardrails**  
- Cannot repeat `calibrate_bench` or `tune_unit`; repeating scrapes the workpiece.  
- Requires 3 work units total; insufficient units prevent processing.  
- Only valid for workflows targeting `output:tune_unit` directly or as a prerequisite.  

**Output**  
`output:tune_unit` produced via the `tune_unit` tool, with `output:calibrate_bench` as a prerequisite.
