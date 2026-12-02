---
name: multi-select-ol12-r13
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **Relocation Sections Required When `cross_city_move` is True**: The `relocation_contact` and `relocation_deadline` fields (section `e`) are included in the draft, aligning with `cross_city_move: true`. This confirms that relocation-related sections are required when the employee is moving between cities.  

2. **Training Section Required When `support_requested` is True**: The `training_session` and `training_date` fields (section `c`) are absent in the draft, despite `support_requested: true`. This suggests a policy gap: the reference data includes training details, but the draft omits section `c`, indicating a failure to apply the rule that training sections are required when relocation support is requested.  

**Evidence Rules Out**:  
- **Section `c` (Training) is Not Required When `cohort_training` is False**: The draft excludes section `c` despite `support_requested: true`. However, the reference data explicitly includes `training_session` and `training_date`, implying that training sections are required when support is requested, regardless of `cohort_training`. This contradiction highlights an untested ambiguity in the policy.  

**Unresolved Alternative**:  
- **Section `f` (Access Slot, Referral Code, Benefit Name) May Be Required Based on `normally_remote`**: The draft excludes section `f`, which contains fields like `access_slot` and `referral_code`. While `normally_remote: true` might suggest remote-related sections, the policy does not explicitly link this flag to section `f`. This creates an unresolved case: whether `normally_remote` necessitates including section `f` or if it is optional.  

**Conclusion**:  
The draft successfully includes sections for relocation and contact details but misses training (`c`) and access-related (`f`) sections. The policy must clarify whether training sections are required when `support_requested` is true, and whether `normally_remote` mandates section `f`. For now, the evidence confirms that relocation sections are required for `cross_city_move`, but other sections remain untested.
