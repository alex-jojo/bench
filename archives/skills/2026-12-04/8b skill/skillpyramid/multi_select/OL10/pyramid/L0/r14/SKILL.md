---
name: multi-select-ol10-r14
description: |
  Provisional Skill: Section Inclusion Rules Based on Employee Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Employee Attributes

**Supported Rules:**  
- **Section "a" (Position & Start Date):** Always required.  
- **Section "b" (Contact Name & Email):** Always required.  
- **Section "d" (Handover Method & Date):** Required if `cross_city_move` is true.  
- **Section "e" (Relocation Contact & Deadline):** Required if `cross_city_move` is true.  
- **Section "x" (Referral Code):** Not required in this case (rewarded 0), but may depend on other untested conditions (e.g., `support_requested` or `normally_remote`).  

**Observations:**  
- The draft included **sections a, b, d, e** (all rewarded 1) and **section x** (rewarded 0).  
- The task failed because **section x** was erroneously included, indicating it is **not required** when `cross_city_move` is true and `support_requested` is false.  
- The policy rules align with the observed rewards for sections a, b, d, e, but **section x**’s inclusion was untested and unsupported by the current evidence.  

**Unresolved Alternatives:**  
- Could **section x** be required under other conditions (e.g., `support_requested` = true)? The evidence here rules it out for this instance.  
- Could **section x** be optional in all cases, with the referral code only required for specific roles? This remains unresolved.  

**Trajectory Evidence:**  
- **Trajectory R14:** Section x was written but not rewarded, confirming it is **not required** when `cross_city_move` = true and `support_requested` = false.  
- **Trajectory R14:** Sections a, b, d, e were correctly included, validating their dependency on `cross_city_move` and other fixed rules.  

**Applicability:**  
This skill applies to cases where `cross_city_move` = true, as it directly dictates the inclusion of sections d and e. It does not establish a universal rule for section x, which may depend on additional, untested attributes.
