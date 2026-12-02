---
name: dependency-w11-r04
description: |
  Provisional Skill: Direct Shaping from Activated Joint with Prerequisite Enforcement
---

### Provisional Skill: Direct Shaping from Activated Joint with Prerequisite Enforcement  
**Supported Rules**:  
- If the work order's target is `output:shape_joint`, explicitly reference the prerequisite dependency skill `dependency-w11-r12` to validate `output:activate_joint` before executing `shape_joint`.  
- Once prerequisites are confirmed, directly apply `shape_joint` to produce `output:shape_joint` without intermediate steps.  
- Submission via `finish_work_order` completes the order when the target output is achieved.  

**Applicability**:  
Valid when the starting stock explicitly includes `output:activate_joint` and the work order’s acceptance rule explicitly names `output:shape_joint` as the sole required output.  

**Workflow**:  
1. [reuse skill: dependency-w11-r12 | when: activate_joint is present | provides: prerequisite for shape_joint]  
2. Run `shape_joint` to produce `output:shape_joint`.  
3. Use `finish_work_order` to submit the output.  

**Inputs / Expected Context**:  
- `output:activate_joint` must be present in starting_stock or previously validated via prerequisite checks.  

**Verification**:  
- Confirm `output:shape_joint` is available after `shape_joint` execution.  
- Ensure `finish_work_order` succeeds with no missing prerequisites.  

**Constraints / Guardrails**:  
- Reusing `dependency-w11-r12` ensures `output:activate_joint` is validated before `shape_joint` execution.  
- No additional steps are required beyond the prerequisite check and direct shaping.  

**Output**:  
- `output:shape_joint` produced via `shape_joint` tool, meeting the target deliverable.
