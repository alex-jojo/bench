---
name: multi-select-ol05-r18
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
**Supported Rules:**  
- **Sections a, b, d, f are required** based on the work order's attributes.  
  - **Section a** (position, start date) is always required.  
  - **Section b** (contact name, email) is always required.  
  - **Section d** (handover method, date) is required when `cross_city_move` is false (as per the work order).  
  - **Section f** (access slot) is required when `normally_remote` is true (as per the work order).  

**Evidence Rules Out:**  
- **Section x** (referral code) is **not required** in this case. The work order's `support_requested` is false, and the reference data includes it, but the policy evaluates sections based on attributes, not reference values. The reward of 0 for section x confirms it was unneeded.  

**Unresolved Alternative:**  
- **Referral code (section x)** may be required in cases where `support_requested` is true, but the current work order's `support_requested` is false. This remains untested and could depend on additional context not captured in the flags.  

**Applicability:**  
- The policy’s fixed rules for section inclusion are validated by the successful inclusion of a, b, d, f, and the exclusion of x. The trajectory confirms that attributes like `cross_city_move` and `normally_remote` directly determine section requirements.  

**Trajectory ID:** R18  
**Observations:**  
- Section x’s inclusion was rejected (reward 0), aligning with the exclusion of relocation-related sections when `support_requested` is false.  
- Sections a, b, d, f were correctly included (reward 1 each), confirming their mandatory status under the given attributes.
