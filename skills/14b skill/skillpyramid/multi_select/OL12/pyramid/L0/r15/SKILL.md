---
name: multi-select-ol12-r15
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from R15):**  
- **Sections a, b, e, f** were required in this case.  
  - **Section a** (position, start_date): Always required (no flags tested here).  
  - **Section b** (contact details): Always required (no flags tested here).  
  - **Section e** (relocation contact/deadline): Included despite `cross_city_move = false` and `company_equipment = false`, but `support_requested = true`.  
  - **Section f** (access slot): Included, though its dependency on flags (e.g., `cohort_training = true`) is unresolved.  

**Evidence-Based Rules:**  
1. **Support Requested (support_requested = true)** likely triggers **Section e** (relocation details), even without a cross-city move.  
   - *Tested*: Yes (R15: `support_requested = true` + Section e included).  
   - *Unruled-out*: Could `cross_city_move = true` also trigger Section e? Not tested here.  

2. **Company Equipment (company_equipment = false)** may exclude equipment-related sections, but no such sections were in the catalog.  

3. **Cohort Training (cohort_training = true)** may relate to **Section f** (access slot), but this link is untested (Section f’s inclusion could depend on other factors like `normally_remote`).  

**Unresolved Alternatives:**  
- Could **Section e** be excluded if `support_requested = false`? Untested.  
- Could **Section f** be omitted if `cohort_training = false`? Untested.  
- Are **Sections a/b** always required regardless of flags? Possibly, but no counterexamples exist.  

**Conclusion:**  
This instance supports a provisional rule: *If `support_requested = true`, include Section e*. Other dependencies (e.g., `cross_city_move`, `cohort_training`) require further testing. Avoid assuming universal rules from single examples.
