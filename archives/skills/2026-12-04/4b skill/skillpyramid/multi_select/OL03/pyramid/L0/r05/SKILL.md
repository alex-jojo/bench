---
name: multi-select-ol03-r05
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes
---

### Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Attributes  
**Supported Rules:**  
1. **Cohort Training (true):** Requires section `d` (training details) if `cohort_training` is true.  
2. **Relocation Support (true):** Requires section `e` (relocation contact/deadline) if `support_requested` is true.  
3. **Cross-City Move (false):** Excludes section `d` (handover method/date) if `cross_city_move` is false.  
4. **Normally Remote (true):** May influence section `f` (access slot/referral code) inclusion.  

**Observations Establish:**  
- Sections `a`, `b`, `c`, and `e` were correctly included in the draft, with all fields matching the reference.  
- Sections `d` and `f` were omitted, despite their fields being populated in the reference.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** Section `d` (handover method/date) is not required because `cross_city_move` is false, even though the reference includes it.  
- **Unresolved:** Section `f` (access slot/referral code) may be required based on `normally_remote` (true), but its inclusion depends on untested policy rules.  

**Alternative Explanations:**  
- The omission of `d` and `f` could result from misinterpretation of policy rules, not from the attributes themselves.  
- The task failure (`task_success`: false) is due to incomplete sections, not incorrect field values.  

**Trajectory Cite:**  
- **Trajectory ID:** R05  
- **Observation:** Final draft missing sections `d` and `f`, despite their fields being valid in the reference.
