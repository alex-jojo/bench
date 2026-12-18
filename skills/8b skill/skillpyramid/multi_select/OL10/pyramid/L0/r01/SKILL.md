---
name: multi-select-ol10-r01
description: |
  **Skill:**
---

**Skill:**  
When an employee is moving from another city (`cross_city_move = true`), the sections **Appointment (a)**, **Equipment handover (d)**, **Anniversary benefit (y)**, and **Referral award (x)** are required, regardless of whether relocation support is requested (`support_requested = false`). This is supported by the trajectory where these sections were added and the task succeeded.  

**Observations:**  
- **Section a (Appointment)**: Added first, rewarded, and retained in the draft.  
- **Section d (Equipment handover)**: Added despite `company_equipment = false`, indicating a policy where equipment handover is required for cross-city moves.  
- **Section y (Anniversary benefit)** and **Section x (Referral award)**: Added without direct evidence linking them to the facts, suggesting these may be default or policy-driven additions.  

**Unresolved Alternatives:**  
- **Section e (Relocation support)**: Not added, but the policy might allow it if relocation support is requested. Since `support_requested = false`, it is excluded.  
- **Section f (Remote access)**: Not added, but `normally_remote = true` could imply its relevance. However, the task succeeded without it, so it may not be required in this context.  

**Rule Applicability:**  
- **Mandatory**: `cross_city_move = true` triggers sections a, d, y, and x.  
- **Conditional**: `company_equipment = false` does not override section d.  
- **Untested**: Sections y and x may depend on unobserved policies (e.g., default inclusion for all new hires).  

**Citations:**  
- Trajectory IDs: R01 (steps 1–4).  
- Observations: Reward for sections a, d, y, x; task success confirms their inclusion.
