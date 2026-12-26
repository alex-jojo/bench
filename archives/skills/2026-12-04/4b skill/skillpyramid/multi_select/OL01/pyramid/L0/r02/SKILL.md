---
name: multi-select-ol01-r02
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Cross-city move (true) requires inclusion of relocation-related sections (e.g., handover details, relocation deadline), but this is contingent on the employee’s request for support (support_requested).**  

**Evidence for inclusion**:  
- The employee is moving cross-city (`cross_city_move: true`) and has a relocation deadline (`relocation_deadline: 2027-07-05`).  
- The reference data includes fields like `relocation_contact`, `relocation_deadline`, and `handover_method`, which are relevant to cross-city moves.  

**Evidence for exclusion**:  
- The employee did **not** request relocation support (`support_requested: false`), which might suggest these sections are optional. However, the reference data explicitly includes them, and the policy requires sections based on attributes, not just requests.  

**Unresolved alternative**:  
- Whether `cross_city_move: true` mandates inclusion of relocation sections regardless of `support_requested` (e.g., even if the employee does not explicitly request support). The current draft omitted these sections, leading to `task_success: false`, but the policy does not clarify this ambiguity.  

**Alternative explanation**:  
- The draft may have omitted sections due to a policy misinterpretation (e.g., assuming `support_requested` negates the need for relocation details) rather than a rule violation. The reference data includes all fields, so the policy likely requires all sections based on attributes, not user requests.  

**Applicability**:  
- **Always required**: Sections tied to `cross_city_move` (e.g., `handover_method`, `relocation_deadline`).  
- **Conditional on `support_requested`**: Relocation-related sections may be required even if `support_requested: false`, depending on the policy’s interpretation.
