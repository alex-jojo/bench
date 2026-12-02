---
name: multi-select-ol12-r19
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Attributes**  
The observations confirm that the employee is moving cross-city (`cross_city_move: true`), has company-issued equipment (`company_equipment: true`), and is normally remote (`normally_remote: true`). The final draft includes sections **a, b, c, d, f** (position, contact details, training, handover, access slot), which align with the attributes:  
- **Section a** (position/start date) is required for all employees.  
- **Section b** (contact details) is included due to the employee’s role and relocation context.  
- **Section c** (training session/date) is required because `cohort_training: true`.  
- **Section d** (handover method/date) is included for cross-city moves.  
- **Section f** (access slot) is required for remote employees.  

**Ruled Out**: Section **e** (relocation details) is not included in the final draft, despite the reference data containing fields like `relocation_contact` and `relocation_deadline`. This is because the employee’s `support_requested: false` and `cross_city_move: true` do not definitively trigger section e’s inclusion under the policy. The evidence does not confirm that relocation support is required in this case.  

**Untested Possibility**: If `support_requested` were `true`, section e might be required. However, the current evidence (support_requested: false) rules out its inclusion.  

**Alternative Explanation**: The absence of section e could reflect a policy that only includes relocation details when explicitly requested, even if a cross-city move occurs. This remains unresolved without further data.  

**Applicability**: The skill applies to cases where `cross_city_move: true` and `support_requested: false`, ensuring sections a, b, c, d, f are included, while section e is excluded unless explicitly requested.
