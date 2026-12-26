---
name: multi-select-ol04-r20
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Relocation support (e)** is required when `support_requested` is true (observed in this case).  
- **Remote access (f)** is required when `normally_remote` is true (observed here).  
- **Equipment handover (d)** is excluded when `company_equipment` is false (observed here).  
- **Referral award (x)** is unrelated to the facts provided and should not be included.  

**Unresolved Alternatives:**  
- The policy does not explicitly link `cross_city_move` to any section, so its applicability remains unclear.  
- `Appointment (a)` and `Onboarding contact (b)` may depend on unstated rules, but their inclusion here is untested.  

**Evidence from Trajectory (R20):**  
- `support_requested = true` → **e** must be included.  
- `normally_remote = true` → **f** must be included.  
- `company_equipment = false` → **d** is excluded.  
- **e** and **f** were omitted in the failed attempt, leading to task failure.  

**Untested Possibility:**  
- `Training schedule (c)` may depend on unstated conditions (e.g., non-cohort training).  

**Excluded Possibility:**  
- `Referral award (x)` is not triggered by any fact in this case.  

**Action:**  
Include **e** and **f** in future drafts for this scenario. Avoid **d** and **x** unless additional facts justify them.
