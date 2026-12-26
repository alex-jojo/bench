---
name: dependency-w10-r07
description: |
  Provisional Skill: Tuning-Station Output Production Sequence with Direct Tool Application
---

### Provisional Skill: Tuning-Station Output Production Sequence with Direct Tool Application

**Purpose**  
Produce the `output:tune_unit` by sequentially applying direct tool operations when inputs are available in starting_stock.

**When to Use**  
- For work orders targeting `output:tune_unit`  
- When required tools (activate_joint, shape_joint, calibrate_bench, tune_unit) have inputs confirmed in starting_stock  

**Inputs / Expected Context**  
- `starting_stock` containing inputs for `activate_joint`, `shape_joint`, and `calibrate_bench`  
- A work order requiring `output:tune_unit` as the final deliverable  

**Workflow**  
1. [reuse skill: direct-tool-application | when: activate_joint input is available | provides: activate_joint output]  
2. [reuse skill: direct-tool-application | when: shape_joint input is available | provides: shape_joint output]  
3. [reuse skill: direct-tool-application | when: calibrate_bench input is available | provides: calibrate_bench output]  
4. [reuse skill: direct-tool-application | when: tune_unit input is available | provides: tune_unit output]  
5. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm all tool outputs (`activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`) appear in `available_outputs` after execution.  
- Validate submission succeeds via `finish_work_order` for local targets.  

**Constraints / Guardrails**  
- Inputs for each tool must be explicitly present in `starting_stock` for direct application.  
- Single-use: Repeating any tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `tune_unit`).  

**Output**  
The `output:tune_unit` ready for submission, with all prerequisites fulfilled via direct tool application.
