---
name: multi-select-ol03-r08
description: |
  Provisional Skill: Section Inclusion Based on Work Order Attributes
---

### Provisional Skill: Section Inclusion Based on Work Order Attributes

**Observed Inclusions (R08):**
- **Sections a, b, c, d** were required in the successful draft.  
  - **Section a** (position, start_date): Always required (no conditional flags tested here).  
  - **Section b** (contact_name, contact_email): Always required.  
  - **Section c** (training_session, training_date): Required when `cohort_training` is **true** (observed in R08).  
  - **Section d** (handover_method, handover_date): Likely required when `company_equipment` is **true** (correlated in R08, but not definitively proven).  

**Untested Possibilities:**  
- Sections for **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) or **benefits** (`benefit_name`) may be conditionally required based on `cross_city_move` or `support_requested`, but these were **not included** in the successful draft (R08).  
- `company_equipment` being **true** might require a separate section (not observed here), but this remains untested.  

**Ruled Out:**  
- No evidence supports that `normally_remote` or `support_requested` (both **false** in R08) influence section inclusion in this case.  

**Limitations:**  
- A single example cannot confirm always/never rules. For instance, `company_equipment` might or might not require a section; further data is needed.  
- Alternative explanations (e.g., handover details being mandatory regardless of `company_equipment`) remain unresolved.  

**Actionable Rule (Provisional):**  
Include **sections a, b, c, d** when their fields are present in the work order. Specifically, **section c** is required if `cohort_training` is **true**. Other sections (e.g., relocation, benefits) require further testing.
