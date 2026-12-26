---
name: multi-select-ol11-r02
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules and Evidence:**
- **Company Equipment (d):** Required when `company_equipment` is true. The trajectory shows this fact is true, so section **d** must be included. The draft in the example omitted this, contributing to task failure.
- **Relocation Support (e):** Required when `support_requested` is true. This fact is explicitly stated, so section **e** is mandatory. The example draft incorrectly included **y** (Anniversary benefit) instead of **e**.
- **Remote Access (f):** Required when `normally_remote` is true. This fact is true, so section **f** must be added. The example draft omitted this, leading to incomplete selection.

**Unresolved Alternatives:**
- **Appointment (a), Onboarding Contact (b), Training Schedule (c):** These were included in the example draft but are not explicitly mandated by the given facts. Their inclusion may depend on unstated policy rules or contextual factors not captured in the provided evidence. However, the task failure suggests they are not required here.
- **Referral Award (x):** Not mentioned in the facts or policy, so it is excluded.

**Excluded Possibilities:**
- **Anniversary Benefit (y):** The example draft included this, but it is unrelated to the facts (`cross_city_move` and `support_requested` do not trigger it). The evidence rules out **y** as required here.

**Conclusion:**  
Select sections **d**, **e**, and **f** based on the facts. Avoid sections unrelated to the explicitly stated conditions (e.g., **y**). Unresolved cases (e.g., **a**, **b**, **c**) require further policy clarification.  

**Cited Trajectory:**  
- `R02` omitted **d**, **e**, and **f**; included **a**, **b**, **c**, **y**; task failed.  
- Reward points were earned for irrelevant sections (**a**, **b**, **c**) but not for required ones (**d**, **e**, **f**).
