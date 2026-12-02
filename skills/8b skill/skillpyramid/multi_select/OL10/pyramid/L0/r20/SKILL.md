---
name: multi-select-ol10-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** Include sections `a` (position, start date), `b` (contact name, email), and `c` (training session, date) when `cohort_training` is true. Sections `a` and `b` are always required, while `c` depends on `cohort_training`.  

**Observations:**  
- **Supported by evidence:**  
  - Sections `a`, `b`, and `c` were included in the successful draft (trajectory ID R20).  
  - `cohort_training: true` directly correlates with the inclusion of section `c` (training details).  
  - Sections `a` and `b` are consistently present in all valid drafts, aligning with their universal necessity (e.g., position, contact info).  
- **Untested possibility:**  
  - Section `d` (relocation support) might be required if `support_requested` is true, but the draft omitted it. This could reflect a policy gap or an alternative condition (e.g., `cross_city_move` being false).  
- **Evidence rules out:**  
  - Sections related to equipment (`company_equipment: false`) or relocation (`cross_city_move: false`) were not included, confirming they are not required here.  
- **Unresolved alternatives:**  
  - The role of `support_requested: true` in requiring additional sections (e.g., relocation contact details) remains untested.  

**Applicability:** This rule applies to the current instance (R20) and similar cases where `cohort_training` is true. Other conditions (e.g., `support_requested`) may require further analysis.
