---
name: multi-select-ol08-r20
description: |
  Provisional Skill: Section Inclusion Based on Fact Alignment
---

### Provisional Skill: Section Inclusion Based on Fact Alignment

**Supported Rules:**
- **Exclude sections contradicted by facts:**  
  - **Section e ("Relocation support")** is excluded because `support_requested` is **false** (employee did not request relocation support).  
  - **Section d ("Equipment handover")** is excluded because `company_equipment` is **false** (no equipment issued).  
  - **Sections x ("Referral award")** and **y ("Anniversary benefit")** are excluded as no facts justify their inclusion (no mention of referrals or anniversaries).  

- **Include sections aligned with facts:**  
  - **Section a ("Appointment")** is included (standard onboarding step).  
  - **Section b ("Onboarding contact")** is included (standard onboarding step).  
  - **Section f ("Remote access")** is included because `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- **Section c ("Training schedule")** is not added, though `cohort_training` is **true**. The policy does not explicitly require this section for cohort training, so its applicability remains uncertain.  
- **Section y ("Anniversary benefit")** is excluded, but no fact explicitly rules it out (though it is unrelated to the request).  

**Evidence:**  
- Trajectory IDs: `R20` (initial request and steps).  
- Observations: Exclusion of `d` and `e` aligns with `company_equipment=false` and `support_requested=false`. Inclusion of `f` aligns with `normally_remote=true`.  

**Applicability:**  
- Always exclude sections directly contradicted by facts (e.g., `d`, `e`).  
- Test sections with ambiguous relevance (e.g., `c`, `x`, `y`) against explicit policy links to facts.  
- Avoid assuming section requirements based on names alone (e.g., `e` for relocation, `d` for equipment).  

**Unresolved Cases:**  
- Whether `c` ("Training schedule") is required for `cohort_training=true` (no policy evidence confirms or denies this link).  
- Whether `x` or `y` could apply under unspecified conditions (no facts support them here).  

This skill emphasizes strict fact-checking for section inclusion and avoids assumptions about implicit policy connections.
