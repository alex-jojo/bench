---
name: multi-select-ol06-r15
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (R15):**  
- **Sections a, b, d, e, f** were included in the successful draft.  
- **Key attributes** present: `cross_city_move: true`, `support_requested: true`, `company_equipment: true`, `normally_remote: true`.  

**Evidence-Driven Rules:**  
1. **Relocation Sections (e):**  
   - Included when `cross_city_move: true` **and** `support_requested: true`.  
   - *Observation:* Both flags were true in R15, and section e (relocation details) was written.  
   - *Untested:* Whether `cross_city_move: false` or `support_requested: false` would exclude this section.  

2. **Handover Method (d):**  
   - Included when `company_equipment: true`.  
   - *Observation:* `company_equipment: true` in R15, and section d (handover method/date) was written.  
   - *Untested:* Whether `company_equipment: false` would omit this section.  

3. **Access Slot (f):**  
   - Always included?  
   - *Observation:* Present in R15, but no flag directly ties to it.  
   - *Unresolved:* Could depend on `normally_remote: true` (as in R15), but this is speculative.  

**Excluded Possibilities (R15):**  
- **Cohort Training (section c):** Not included, though `cohort_training: false`.  
  - *Evidence:* No section for training details (e.g., `training_session`, `training_date`) was written.  
  - *Rule Out:* If `cohort_training: false`, section c is excluded.  

**Unresolved Alternatives:**  
- **Section b (contact info):** Always required?  
  - *Observation:* Included in R15, but no flag explicitly mandates it.  
  - *Alternative:* May be required by policy regardless of flags.  

**Limitations:**  
- A single example cannot confirm "always" or "never" rules.  
- Other combinations of flags (e.g., `normally_remote: false`) may alter section requirements.  

**Actionable Guidance:**  
- Include sections e and d when their corresponding flags (`cross_city_move`, `support_requested`, `company_equipment`) are true.  
- Verify section b and f against policy, as their inclusion may be mandatory.  
- Test scenarios with conflicting flags (e.g., `cross_city_move: true` but `support_requested: false`) to refine rules.
