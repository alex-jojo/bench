---
name: multi-select-mr12-r07
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `remote_attendees` is true and `training` is true, devices **a**, **b**, and **d** must be on. All other devices must be off.  

**Evidence for Inclusion:**  
- In trajectory **R07**, the booking had `remote_attendees: true` and `training: true`. The successful steps turned on **a**, **b**, and **d** (rewarded with +1 each), and turned off **e** and **f** (initially on). However, the final state included **y**, which was not rewarded, suggesting it was incorrectly activated. This aligns with the rule that only **a**, **b**, and **d** should be on.  

**Evidence for Exclusion:**  
- Device **y** was turned on but earned **0 reward**, indicating it was not required for this setup. The task failed despite this action, confirming **y** should be off.  

**Unresolved Alternatives:**  
- The policy may involve interactions with other attributes (e.g., `presentation`, `large_meeting`). This example does not test those conditions.  
- The role of **d** (initially on) being retained despite `large_meeting: false` is untested in this case.  

**Applicability:**  
This rule applies to bookings with `remote_attendees: true` and `training: true`. It does not address other combinations (e.g., `presentation: true`).  

**Caveat:**  
A single example cannot establish an "always" rule. Further testing is needed to confirm this pattern holds across other bookings with the same attributes.
