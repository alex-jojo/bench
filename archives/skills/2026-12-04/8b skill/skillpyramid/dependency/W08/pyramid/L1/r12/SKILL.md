---
name: dependency-w08-r12
description: |
  Provisional Skill: **Shaped Joint Requires Activation and Core Treatment with Treated Core**
---

### Provisional Skill: **Shaped Joint Requires Activation and Core Treatment with Treated Core**

**Purpose**  
Ensure `output:shape_joint` is produced by first generating `output:treat_core` via the treat-core-production skill, then validating prerequisites.

**When to Use**  
Valid when `output:shape_joint` is the deliverable and `output:treat_core` is not pre-existing in starting stock.

**Inputs / Expected Context**  
- No prerequisites required for direct production.  
- `output:treat_core` must be generated via treat-core-production.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: activate-joint-production | when: activate_joint required | provides: activate_joint]  
3. [reuse skill: shape-joint-production | when: shape_joint required | provides: shape_joint]  
4. Inspect available_outputs to confirm `output:shape_joint` is present.  
5. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm `output:treat_core`, `output:activate_joint`, and `output:shape_joint` are in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur.  

**Constraints / Guardrails**  
- Reusing treat-core-production ensures single-use compliance for `output:treat_core`.  
- Repeating `treat_core` when already present causes `candidate_void` failure.  

**Output**  
- `output:shape_joint` produced via sequential reuse of treat-core-production, activate-joint-production, and shape-joint-production.
