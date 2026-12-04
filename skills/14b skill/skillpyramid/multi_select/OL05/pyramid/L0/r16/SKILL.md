---
name: multi-select-ol05-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `support_requested` is **true** and `cross_city_move` is **false**, the **relocation support section** is **not required** in the onboarding letter.  

**Evidence:**  
- In trajectory **R16**, `support_requested` was **true** but `cross_city_move` was **false**. The draft included sections **a**, **b**, and **f** (position/start date, contact info, access slot) but **no relocation-specific section**. The task succeeded, confirming that the absence of a relocation section was valid under these conditions.  

**Exclusion:**  
- The evidence **rules out** the necessity of a relocation section when `cross_city_move` is **false**, even if `support_requested` is **true**.  

**Unresolved Alternatives:**  
- It is **unclear** whether other attributes (e.g., `normally_remote`, `company_equipment`) influence the inclusion of sections like **f** (access slot) or **training-related sections**. For example, `normally_remote` was **true** in this case, and section **f** was included, but this may be coincidental or tied to other unobserved conditions.  

**Applicability:**  
- This rule applies to scenarios where `cross_city_move` is **false**, regardless of `support_requested`. Further testing is needed to confirm if other attributes (e.g., `normally_remote`) independently trigger section inclusion.  

**Citations:**  
- Trajectory **R16** (task_success: true, draft: sections **a**, **b**, **f**).
