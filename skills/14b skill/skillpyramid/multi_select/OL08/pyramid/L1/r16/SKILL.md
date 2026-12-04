---
name: multi-select-ol08-r16
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Delegation:**  
[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating work order flags for section inclusion | provides: list of required section IDs (a, b, c, d, e, f) based on attribute flags]

**Contextual Workflow Integration:**  
This skill delegates the core flag-to-section mapping logic to the shared atomic capability while retaining its role as a provisional implementation for onboarding letter generation. The reuse reference ensures consistent policy application across all skills that require section inclusion evaluation.

**Preserved Constraints:**  
- Sections a (position/start date) and b (contact info) are always included  
- Section c (training details) is conditionally included based on `cohort_training`  
- Section e (relocation details) is conditionally included based on `support_requested`  
- Section f (access slot) is conditionally included based on `normally_remote`  
- Section d (equipment issuance) is conditionally included based on `company_equipment`  

**Verification Adjustments:**  
Confirm the reuse reference correctly maps to the shared skill and that all required sections are included without duplication by cross-referencing the generated draft against the work order's flag states.
