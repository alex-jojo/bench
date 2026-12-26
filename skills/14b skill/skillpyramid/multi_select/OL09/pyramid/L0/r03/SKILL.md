---
name: multi-select-ol09-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Equipment handover (d)** is required when `company_equipment` is true (observed here).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  

**Observations:**  
- The trajectory included `e` (correctly added due to `support_requested = true`), but excluded `d` and `f` (both required by their respective facts).  
- Unneeded sections like `x` (Referral award) and `y` (Anniversary benefit) were added, which are unrelated to the facts.  
- `a` (Appointment) and `b` (Onboarding contact) were added but their necessity is unresolved; the policy does not explicitly link them to the observed facts.  

**Unresolved Alternatives:**  
- The policy does not clarify whether `a` or `b` are required for all onboarding tasks.  
- The failure to include `d` and `f` in the draft caused the task to fail, despite `e` being correctly added.  

**Evidence:**  
- `support_requested = true` → `e` must be included (observed in steps).  
- `company_equipment = true` → `d` must be included (not observed in steps).  
- `normally_remote = true` → `f` must be included (not observed in steps).  
- `cross_city_move = false` and `cohort_training = false` do not trigger any sections in this case.  

**Conclusion:**  
Future tasks must include **d**, **e**, and **f** when their respective facts are true. Avoid adding sections like `x` and `y` unless explicitly required by other facts. The applicability of `a` and `b` remains uncertain without further policy clarification.  

**Trajectory IDs:** R03 (observed in steps and outcome).
