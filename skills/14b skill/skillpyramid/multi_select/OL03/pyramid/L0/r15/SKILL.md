---
name: multi-select-ol03-r15
description: |
  Provisional Skill for Onboarding Letter Sections
---

### Provisional Skill for Onboarding Letter Sections

**Established Rules from Observations (R15):**
- **Sections `a` and `b` are always required** (position/start date and contact info) regardless of employee attributes.  
- **Section `e` (relocation details)** is included when both `cross_city_move` and `support_requested` are **true**.  
- **Section `f` (access slot)** is included when `normally_remote` is **true**.  

**Unresolved Alternatives:**  
- The evidence does not confirm whether `section f` is required **only** when `normally_remote` is true (as in this case) or if it might also apply in other scenarios (e.g., when `company_equipment` is true).  
- No data exists to confirm whether `section e` is excluded if either `cross_city_move` or `support_requested` is false (e.g., if `support_requested` is false but `cross_city_move` is true).  

**Excluded Possibilities:**  
- The inclusion of `section e` when **only one** of `cross_city_move` or `support_requested` is true (e.g., `cross_city_move`=true and `support_requested`=false) is **not confirmed** by this data but also **not ruled out**.  

**Policy Note:**  
This skill applies to the current instance but must be validated against additional cases to confirm dependency rules (e.g., testing `section f` when `normally_remote`=false).
