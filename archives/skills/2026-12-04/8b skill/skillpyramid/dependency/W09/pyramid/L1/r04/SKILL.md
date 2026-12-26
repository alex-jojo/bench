---
name: dependency-w09-r04
description: |
  Provisional Skill: Direct Shaping of Activated Joint with Core Treatment
---

### Provisional Skill: Direct Shaping of Activated Joint with Core Treatment  
**Purpose**  
Execute core treatment and joint shaping to generate the target output `output:shape_joint` when `output:activate_joint` is available.  

**When to Use**  
- When `output:shape_joint` is the target and `output:activate_joint` is pre-present.  
- When `output:treat_core` is a prerequisite for `output:activate_joint` (e.g., in workflows requiring core treatment before joint shaping).  

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` or allow `treat_core` to be applied first.  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: core treatment required | provides: output:treat_core]  
2. Apply `treat_core` tool to generate `output:treat_core` (if not already present).  
3. Verify output availability via inspection.  
4. Apply `shape_joint` tool to `output:activate_joint` to produce `output:shape_joint`.  
5. Confirm `output:shape_joint` is in `available_outputs` after execution.  
6. Submit via `finish_work_order` once target is achieved.  

**Verification**  
- Confirm `output:treat_core` and `output:shape_joint` are in `available_outputs`.  
- Ensure both operations are recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat_core` or `shape_joint` after success scraps the workpiece.  
- Prerequisite dependency: `treat_core` must be applied before `shape_joint` if `output:activate_joint` requires prior treatment.  

**Output**  
- `output:shape_joint` produced by the joint-shaping station.
