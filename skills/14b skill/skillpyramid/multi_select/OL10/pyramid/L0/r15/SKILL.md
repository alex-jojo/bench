---
name: multi-select-ol10-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `cross_city_move` is **false**, the **relocation support section** (e.g., section `e`) is **not required**, even if `support_requested` is **true**.  

**Observations:**  
- In trajectory **R15**, `cross_city_move` was **false**, and the draft omitted the relocation support section (no section `e` was written). The task failed, but this omission was **not penalized** in the step rewards, suggesting it was not required.  
- The presence of `support_requested: true` did **not** trigger inclusion of a relocation section, indicating that `cross_city_move` is a **critical condition** for requiring such a section.  

**Unresolved Alternatives:**  
- Whether `normally_remote: true` affects the inclusion of remote-work-related sections (e.g., access slot or equipment) remains **untested** in this case.  
- The duplicate section `a` in the final draft caused task failure, but this does **not** invalidate the rule about `cross_city_move` and relocation sections.  

**Evidence Summary:**  
- **Rules out:** Relocation support sections are **not required** when `cross_city_move` is **false** (trajectory R15).  
- **Untested:** The interaction between `normally_remote` and other sections (e.g., equipment or access) is **not resolved** here.
