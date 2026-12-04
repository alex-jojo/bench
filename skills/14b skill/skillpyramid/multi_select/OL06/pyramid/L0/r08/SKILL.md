---
name: multi-select-ol06-r08
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules (from trajectory R08):**  
1. **Sections a and b are always required** (position/start_date, contact details) regardless of attributes.  
2. **Section e (relocation info)** is included when `support_requested` is **true**, even if `cross_city_move` is **false**.  
3. **Section f (access slot)** is included when `normally_remote` is **true**.  

**Evidence:**  
- In R08, `support_requested: true` and `normally_remote: true` directly correlate with the inclusion of sections e and f.  
- Sections a and b were included unconditionally, aligning with their presence in all historical successful drafts (not shown here but implied by policy).  

**Unresolved Alternatives:**  
- Could `cross_city_move` also trigger section e? Not ruled out here (it was false in R08, but section e was still included).  
- Could `company_equipment` or `cohort_training` affect other sections? No evidence in this case.  

**Provisional Policy:**  
Include:  
- **a** (always)  
- **b** (always)  
- **e** if `support_requested: true`  
- **f** if `normally_remote: true`  

**Untested Possibilities:**  
- Whether `cross_city_move: true` alone would include section e.  
- Whether `company_equipment: true` affects sections unrelated to a/b/e/f.  

**Note:** A single example cannot confirm these rules as universal; further testing is required.
