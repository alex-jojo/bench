---
name: multi-select-ol11-r16
description: |
  Provisional Skill for Onboarding Letter Preparation
---

### Provisional Skill for Onboarding Letter Preparation

**Observed Rules:**
1. **Section e (Relocation)** is included when `cross_city_move` is true, but its fields must match the reference data exactly (e.g., `relocation_contact` must be "Jo Vale", not "Chris Lane" as in the failed attempt).  
   - *Evidence*: Trajectory R16 included section e with `cross_city_move=true`, but the incorrect `relocation_contact` caused a reward of 0 for that step.  
2. **Section d (Handover)** is required when `handover_method` and `handover_date` are provided in the reference data.  
   - *Evidence*: Section d was correctly included in R16 with valid fields.  
3. **Section a (Position/Start Date)** and **section b (Contact Info)** are always required, as they were included in all successful steps.  

**Unresolved Alternatives:**
- **Company equipment (flag `company_equipment=true`)** may require an additional section (e.g., "equipment details") not present in R16’s draft. This remains untested, as the task failed before verification.  
- **Support_requested=false** might exclude sections related to relocation benefits, but the presence of `cross_city_move=true` in R16 forced inclusion of section e regardless.  

**Excluded Possibilities:**
- The failed attempt does not rule out that `normally_remote=false` could require a section about on-site setup (e.g., "workspace details"), as this was not tested.  

**Conclusion:**  
Include sections a, b, d, and e when applicable, ensuring fields are copied verbatim from the reference. Verify `relocation_contact` and `company_equipment`-related sections for accuracy. Test whether `support_requested` overrides `cross_city_move` for section e.  

*Cite: Trajectory R16, steps 1–5, task_success=false due to incorrect `relocation_contact` in section e.*
