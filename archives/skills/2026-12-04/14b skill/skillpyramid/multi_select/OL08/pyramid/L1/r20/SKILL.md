---
name: multi-select-ol08-r20
description: |
  Provisional Skill: Onboarding Section Inclusion Rules (Instance R20) [reuse skill: evaluate-flags-for-section-inclusion | when: evaluating section inclusion rules | provides: determines required sections based on work order flags]
---

### Provisional Skill: Onboarding Section Inclusion Rules (Instance R20)

**Supported Rules:**  
1. **Section `a` (Position/Start Date)** is required when `normally_remote` is **true** (observed in T21 with `normally_remote: true` and `section a` included).  
2. **Section `b` (Contact Info)** is always required (included in T21 regardless of flags).  
3. **Section `c` (Training Details)** is required when `cohort_training` is **true** (T21: `cohort_training: true` and `section c` included).  
4. **Section `e` (Relocation Contact/Deadline)** is required when `cross_city_move` is **true** (T21: `cross_city_move: true` and `section e` included).  
5. **Section `f` (Access Slot)** is required when `handover_method` is "desk pickup" (T21: `handover_method: "desk pickup"` and `section f` included).  

**Unresolved Alternatives:**  
- **Company Equipment (`company_equipment`)**: No section was included for equipment issuance (`company_equipment: false` in T21). Unclear if this attribute directly maps to a section or if other factors (e.g., `normally_remote`) override it.  
- **Relocation Support (`support_requested`)**: `support_requested: false` in T21, but `section e` was still included. Evidence does not rule out that `section e` might be required regardless of `support_requested`.  

**Excluded Possibilities:**  
- **Section `d` (Benefits)**: Not included in T21 despite `benefit_name` being present in the reference. The evidence rules out that `benefit_name` alone triggers section `d` (no other episodes confirm this).  
- **Section `g` (Referral Code)**: Not included in T21 despite `referral_code` being present. The evidence rules out that `referral_code` alone triggers section `g` (no other episodes confirm this).  

**Caveat:**  
A single episode (T21) cannot establish universal rules. For example, `section e` might be required for all `cross_city_move: true` cases, but this requires testing with other episodes where `cross_city_move: true` and `support_requested: true` to confirm.
