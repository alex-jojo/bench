---
name: dependency-w08-r01
description: |
  Produce treat_core via reusable treat-core-production skill for direct delivery
---

### Direct Treated Core Production
**Purpose**  
Generate `output:treat_core` using the reusable treat-core-production skill when required as the sole deliverable.

**When to Use**  
Valid when the work order explicitly requires `output:treat_core` as the sole deliverable and no other processing steps are mandated.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- No prerequisites required for direct production.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. Inspect available_outputs to confirm `output:treat_core` is present.  
3. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance.  
- Repeating `treat_core` when already present causes `candidate_void` failure.

**Output**  
- `output:treat_core` produced via the treat-core-production skill
