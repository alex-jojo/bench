---
name: multi-select-ol07-r09
description: |
  Provisional Skill for Onboarding Letter Sections
---

### Provisional Skill for Onboarding Letter Sections

**Rule:**  
Include sections **a**, **b**, and **e** when `cross_city_move` is true and `support_requested` is true. Exclude section **y** when `company_equipment` is true, even if a `benefit_name` is provided in the reference.

**Observations from Trajectory R09:**  
- Sections **a** (position/start date), **b** (contact info), and **e** (relocation details) were correctly included and rewarded.  
- Section **y** (benefit) was appended but earned **0 reward**, indicating it was **not required** under the current conditions (`company_equipment: true`).  
- The final draft failed because section **y** was included erroneously, violating the policy of exact section requirements.

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Whether section **y** is required when `company_equipment: false` (e.g., if benefits are tied to equipment issuance).  
- **Ruled Out:** Section **y** is **not required** when `company_equipment: true`, as evidenced by the 0 reward in this case.  

**Alternative Explanations Preserved:**  
- The policy might tie section **y** to other attributes (e.g., `normally_remote`), but this case does not test that scenario.  
- The reward for section **y** could reflect a temporary system error, but the trajectory’s failure aligns with excluding it here.  

**Applicability:**  
This rule applies to cases where `cross_city_move: true`, `support_requested: true`, and `company_equipment: true`. Other combinations (e.g., `company_equipment: false`) require further testing.
