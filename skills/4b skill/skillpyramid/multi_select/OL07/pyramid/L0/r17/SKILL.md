---
name: multi-select-ol07-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  

**Supported Rules:**  
1. **Section `e` (Relocation Details)** is required when `cross_city_move` is true. The observed work order has `cross_city_move: true`, and the draft includes section `e` with correct fields (`relocation_contact` and `relocation_deadline`). This aligns with the policy that relocation sections are required for cross-city moves.  
2. **Section `d` (Handover Method)** is **not required** when `support_requested` is false. The draft excludes section `d`, despite `cross_city_move: true`. The evidence rules out its inclusion here because `support_requested: false` (as per the work order).  

**Unresolved Alternative:**  
- **Possibility:** Section `d` (handover method) might be required regardless of `support_requested` status. However, the observed draft excludes it, and the task success confirms that only the included sections (`a`, `b`, `e`) are correct. This suggests the policy explicitly excludes `d` when `support_requested` is false, though this rule is not universally tested in other scenarios.  

**Preserved Alternatives:**  
- Section `c` (training session) is not included in the draft, but the work order has `training_session: TR-4637` and `training_date: 2027-08-17`. The policy may require training sections only if `cohort_training` is true, which is false in this case. Thus, `c` is excluded, but this rule remains untested in other contexts.  

**Key Evidence:**  
- The successful draft includes `a`, `b`, and `e` (correct fields) and excludes `d` (no field added).  
- The work order’s `support_requested: false` directly rules out section `d`’s inclusion, as per the policy.  
- The task success confirms that only the included sections are valid, with no errors in their fields.
