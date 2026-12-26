---
name: multi-select-ol10-r14
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules**  
- **Appointment (a)** is required for all new hires, as it was included in the successful draft.  
- **Referral award (x)** and **Anniversary benefit (y)** are added when `cross_city_move` is **true**, even if `support_requested` is **false** (observed in trajectory R14).  

**Applicability**  
- The inclusion of `x` and `y` correlates with the employee moving from another city (`cross_city_move = true`), but this is based on a single example. Further evidence is needed to confirm this pattern.  
- `company_equipment = true` and `normally_remote = false` did not trigger sections like `d` (Equipment handover) or `f` (Remote access) in this case, suggesting other conditions may govern those sections.  

**Unresolved Alternatives**  
- It is unclear whether `x` and `y` are tied to `cross_city_move` or if they are standard for all new hires.  
- The absence of `d` (Equipment handover) despite `company_equipment = true` may indicate additional policy criteria not reflected in this example.  

**Citations**  
- Trajectory R14: `cross_city_move = true`, `support_requested = false`, and sections `x` and `y` were added.  
- No evidence rules out `x` or `y` being required for other conditions (e.g., `normally_remote = false`).  

This skill prioritizes observed patterns while preserving alternative explanations.
