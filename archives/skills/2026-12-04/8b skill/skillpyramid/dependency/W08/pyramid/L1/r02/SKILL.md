---
name: dependency-w08-r02
description: |
  Form a Core from Treated Stock using treat_core
---

### Form Core from Treated Stock  
**Purpose**  
Produce `output:form_core` by first ensuring `output:treat_core` is available through a reusable production skill.

**When to Use**  
Valid for work orders requiring `output:form_core` as the deliverable, with `output:treat_core` as a prerequisite.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- No prerequisites required for direct production.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. Inspect available_outputs to confirm `output:treat_core` is present.  
3. Run `form_core` to produce `output:form_core`.  
4. Inspect post-processing to verify `output:form_core` is confirmed.  
5. Submit via `finish_work_order` to complete the work order.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` post-reuse.  
- Ensure `output:form_core` is confirmed via inspection before submission.  

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for `treat_core`.  
- Repeating `form_core` when already present causes `candidate_void` failure.  

**Output**  
- `output:form_core` produced via the form_core tool after ensuring `output:treat_core` is available.
