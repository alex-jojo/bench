---
name: mx-mx09-h15
description: |
  Skill that delegates priority assignment to the standardized priority-assignment-conditions skill
---

### Skill:  
**Delegates priority assignment to the standardized priority-assignment-conditions skill.**

**Observations:**  
- This skill now uses the shared priority-assignment-conditions skill to evaluate email priority, ensuring consistency with organizational policy.  
- The original logic (prioritizing deadlines over executives) has been replaced with the standardized condition evaluation order:  
  1. **a/b/c** (service failure, customer impact, no workaround) → **P0**  
  2. **d/e** (deadline, executive) → **P1**  
  3. **f** (urgent request) → **P2**  
  4. Default → **P3**  

**Unresolved Alternative:**  
The original logic (prioritizing deadlines over executives) may conflict with the standardized policy. This requires validation with historical feedback records to ensure alignment with organizational priorities.

**Guidance:**  
- Always delegate to the priority-assignment-conditions skill for consistent priority evaluation.  
- Ensure email content includes facts **a** (service failure), **b** (customer impact), **c** (no workaround), **d** (deadline), **e** (executive), or **f** (urgent request) for accurate assignment.  
- Verify that the skill's output aligns with historical feedback and organizational policy.

[reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: structured condition-based priority assignment]
