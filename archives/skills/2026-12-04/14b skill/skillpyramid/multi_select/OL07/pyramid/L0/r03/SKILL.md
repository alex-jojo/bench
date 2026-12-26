---
name: multi-select-ol07-r03
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Conditions (Episode R03):**  
- `company_equipment`: true  
- `support_requested`: true  
- `normally_remote`: true  
- `cohort_training`: false  
- `cross_city_move`: false  

**Section Inclusion Evidence:**  
1. **Sections a & b (Position/Start Date, Contact Info):**  
   - Always included in the draft, regardless of attributes.  
   - No conditional logic observed for these sections.  

2. **Section d (Handover Method/Date):**  
   - Included when `company_equipment` is **true**.  
   - **Evidence supports**: Company equipment issuance triggers handover details.  
   - **Untested**: Whether this applies when `company_equipment` is false.  

3. **Section e (Relocation Contact/Deadline):**  
   - Included when `support_requested` is **true**.  
   - **Evidence supports**: Relocation support requests trigger relocation details.  
   - **Untested**: Whether this applies when `support_requested` is false.  

4. **Section f (Access Slot):**  
   - Included when `normally_remote` is **true**.  
   - **Evidence supports**: Remote work status triggers access slot details.  
   - **Untested**: Whether this applies when `normally_remote` is false.  

**Excluded Possibilities:**  
- No evidence suggests `cohort_training` or `cross_city_move` influence section inclusion in this episode.  
- No evidence supports conditional inclusion of sections a/b based on attributes.  

**Unresolved Alternatives:**  
- Could `section d` be required even when `company_equipment` is false? (Untested)  
- Could `section e` be required without `support_requested`? (Untested)  
- Could `section f` be required for on-site employees (`normally_remote` = false)? (Untested)  

**Rule Applicability:**  
- **Always required**: Sections a, b (based on this episode).  
- **Conditional**: Sections d, e, f depend on `company_equipment`, `support_requested`, and `normally_remote`, respectively.  
- **No rules**: For `cohort_training` or `cross_city_move`.  

**Caveat:**  
A single episode cannot establish universal rules. These observations are provisional and require validation across additional scenarios.
