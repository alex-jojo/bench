---
name: dependency-w08-r15
description: |
  Calibrate Bench Prerequisite Dependency with Reused Treat Core
---

### Calibrate Bench Prerequisite Dependency  
**Purpose**  
Execute prerequisite steps for `calibrate_bench` while reusing the `treat_core` operation through a dedicated production skill.

**When to Use**  
Valid for workflows requiring `calibrate_bench` after completing `treat_core`, `activate_joint`, `shape_joint`, and `form_core`.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- No prerequisites required for direct production of `treat_core`.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: activate-joint-production | when: activate_joint required | provides: activate_joint]  
3. [reuse skill: shape-joint-production | when: shape_joint required | provides: shape_joint]  
4. [reuse skill: form-core-production | when: form_core required | provides: form_core]  
5. Attempt `calibrate_bench` tool execution.  
6. Inspect available_outputs to confirm all required outputs are present.  
7. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm `output:treat_core`, `output:activate_joint`, `output:shape_joint`, and `output:form_core` are in `available_outputs` post-processing.  
- Ensure `calibrate_bench` execution does not fail due to missing_processing_prerequisite.  

**Constraints / Guardrails**  
- Reusing dedicated production skills ensures single-use compliance for each operation.  
- Repeating any operation when already present causes `candidate_void` failure.  
- `calibrate_bench` may still fail if unlisted prerequisites exist.  

**Output**  
- All prerequisite outputs for `calibrate_bench` produced via dedicated production skills.
