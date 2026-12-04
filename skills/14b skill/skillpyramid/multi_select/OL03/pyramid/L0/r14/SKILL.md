---
name: multi-select-ol03-r14
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (R14):**  
- **Sections Included:** `a` (position/start date), `b` (contact info), `d` (handover), `e` (relocation).  
- **Flags:** `company_equipment = true`, `support_requested = true`.  

**Supported Rules:**  
1. **Always Required:**  
   - Sections `a` and `b` are included regardless of flags (position/start date and contact info are foundational).  

2. **Conditional Inclusion:**  
   - **Section `d` (handover):** Included when `company_equipment = true` (equipment issuance necessitates handover logistics).  
   - **Section `e` (relocation):** Included when `support_requested = true` (relocation support triggers details like contact and deadlines).  

**Unresolved Alternatives:**  
- Could `section e` also depend on `cross_city_move`? The evidence here rules this out: `cross_city_move = false` but `support_requested = true` still triggered section `e`.  
- Could `section d` be required irrespective of `company_equipment`? Not confirmed; this case aligns with the hypothesis but lacks contradictory data.  

**Limitations:**  
- A single example cannot confirm universal rules. For instance, `normally_remote` or `cohort_training` might influence other sections not observed here.  
- Alternative explanations (e.g., all sections are always required) remain possible without further data.  

**Actionable Guidance:**  
- Prioritize sections `a` and `b` unconditionally.  
- Include `d` if `company_equipment = true`, and `e` if `support_requested = true`.  
- Reserve judgment on other attributes until more trajectories are analyzed.
