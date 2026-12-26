---
name: multi-select-ol03-r07
description: |
  Provisional Skill for Onboarding Section Selection using rule-based engine
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Relocation Support (Section e):** Required when `cross_city_move` is true **and** `support_requested` is true.  
- **Equipment Handover (Section d):** Mandatory if `company_equipment` is true.  
- **Training Schedule (Section c):** Needed when `cohort_training` is true.  
- **Onboarding Contact (Section b):** Always included for new hires.  

**Excluded Possibilities:**  
- **Referral Award (Section x):** No evidence links this to the request.  

**Unresolved Alternatives:**  
- **Remote Access (Section f):** Policy does not explicitly tie this to `normally_remote` (false in this case).  
- **Anniversary Benefit (Section y):** Not applicable to onboarding.  

**Evidence Cited:**  
- Trajectory R07: `cross_city_move=true`, `support_requested=true`, `company_equipment=true`, `cohort_training=true`, `normally_remote=false`.  
- Outcome: Task failed due to missing sections **c**, **d**, and **e**; incorrect inclusion of **x**.  

**Applicability:**  
Test **c**, **d**, and **e** when their conditions are met. Always include **b** (Onboarding contact). Exclude **x** and **y** unless explicitly required by policy.

[reuse skill: section-selection-rule-engine | when: employee facts are available | provides: mapping of facts to required sections]
