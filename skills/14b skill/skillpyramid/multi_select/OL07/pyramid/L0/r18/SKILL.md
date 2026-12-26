---
name: multi-select-ol07-r18
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When `support_requested` is **true**, **Referral award (x)** is included in the draft. This is supported by the trajectory where `support_requested = true` and `x` was added (rewarded). However, this does not confirm a direct policy link between `support_requested` and `x`, as the name mismatch suggests alternative explanations (e.g., `x` might depend on other facts not observed here).  

**Observations:**  
- **Inclusion:** `Appointment (a)` and `Training schedule (c)` were added and rewarded, but their dependency on the facts (e.g., `cross_city_move`, `normally_remote`) is unresolved.  
- **Exclusion:** `Relocation support (e)` was not added, though `support_requested = true`. This rules out a direct requirement for `e` in this case, but does not confirm its irrelevance in other scenarios.  
- **Unresolved Alternatives:** `Anniversary benefit (y)` and `Referral award (x)` were added, but their factual basis (e.g., `normally_remote`, `company_equipment`) is untested.  

**Trajectory Evidence:**  
- Trajectory `R18` shows `x` and `y` were rewarded despite no explicit policy linkage to the observed facts.  
- `e` was not added, though `support_requested = true`, indicating it is not always required.  

**Limitations:**  
A single example cannot confirm or refute broader policy rules. Alternative explanations (e.g., `x` depending on `company_equipment` or `normally_remote`) remain plausible.
