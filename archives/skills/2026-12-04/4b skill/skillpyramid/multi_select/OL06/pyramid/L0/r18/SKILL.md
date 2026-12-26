---
name: multi-select-ol06-r18
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **Sections a, b, d, e are included** in the draft when:  
   - `support_requested` is true (relocation details in section e).  
   - `company_equipment` is true (no direct link to included sections, but section c is excluded).  
   - `cross_city_move` is false (handover details in section d are included despite this).  
   - `normally_remote` and `cohort_training` flags do not directly influence the included sections.  

2. **Section c (equipment-related)** is **not included** in the draft, despite `company_equipment` being true. This suggests a policy where equipment details are required only if `cross_city_move` is true, but this remains untested.  

**Evidence for Inclusion:**  
- **Sections a, b, d, e** are included because their fields match the work order’s reference data.  
- **Section e** is included due to `support_requested` being true, even though `cross_city_move` is false.  

**Evidence for Exclusion:**  
- **Section c** is excluded despite `company_equipment` being true. This could indicate a policy that requires equipment details only for cross-city moves, but this rule is not confirmed by the trajectory.  

**Unresolved Alternatives:**  
- **Section c** may be required when `company_equipment` is true, regardless of `cross_city_move`. The trajectory does not confirm this, as the draft omits section c.  
- **Section c** might be required only if `normally_remote` is true, but this is not supported by the current evidence.  

**Conclusion:**  
The draft includes sections a, b, d, e based on `support_requested` and `cross_city_move` flags. Section c’s exclusion remains unverified, suggesting further testing is needed to determine its inclusion criteria.
