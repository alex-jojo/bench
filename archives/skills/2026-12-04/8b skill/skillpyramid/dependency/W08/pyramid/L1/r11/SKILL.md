---
name: dependency-w08-r11
description: |
  Provisional Skill: Form Core Requires Shaped Joint, Activated Joint, and Treated Core
---

### Provisional Skill: Form Core Requires Shaped Joint, Activated Joint, and Treated Core  

**Supported Rules:**  
- **Dependency Rule:** `form_core` requires `shape_joint`, `activate_joint`, and `treat_core` as inputs.  
- **Order Rule:** `shape_joint` and `treat_core` must be completed before `form_core` can be initiated.  

**Inputs / Expected Context**  
- Starting stock may contain `output:shape_joint` (optional) and `output:activate_joint` (optional).  
- `treat_core` must be produced via the `treat_core` tool or available in starting stock.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
3. [reuse skill: dependency-w08-r03 | when: activate_joint required | provides: activate_joint]  
4. [reuse skill: dependency-w08-r02 | when: form_core required | provides: form_core]  
5. Inspect available_outputs to confirm `output:form_core` is present.  
6. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm `output:treat_core`, `output:shape_joint`, `output:activate_joint`, and `output:form_core` are in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur for any step.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for `treat_core`.  
- Reusing `dependency-w08-r03`, `dependency-w08-r04`, and `dependency-w08-r02` ensures correct prerequisite order and single-use compliance.  
- Repeating any step when outputs are already present causes `candidate_void` failure.  

**Output**  
- `output:form_core` produced via the form_core tool after completing all prerequisites.
