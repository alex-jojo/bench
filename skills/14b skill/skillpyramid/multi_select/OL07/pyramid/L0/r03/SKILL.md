---
name: multi-select-ol07-r03
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Required Sections:**  
  - **e (Relocation support)** is required if `support_requested` is true (observed in this case).  
  - **d (Equipment handover)** is required if `company_equipment` is true (observed).  
  - **f (Remote access)** is required if `normally_remote` is true (observed).  

**Untested Possibilities:**  
- Sections **a (Appointment)**, **c (Training schedule)**, **x (Referral award)**, **y (Anniversary benefit)** are not required by the observed facts. Their inclusion in the draft (steps 1, 2, 6, 7) was unrewarded, indicating they are not mandated by the policy.  

**Excluded Cases:**  
- **c (Training schedule)** is excluded because `cohort_training` is false, and no evidence links it to other facts.  
- **a (Appointment)** and **x/y (Referral/Anniversary)** are excluded as they are unrelated to the observed attributes (`cross_city_move` is false, no referral or anniversary data is provided).  

**Unresolved Alternatives:**  
- The policy may allow optional sections not tied to the five facts, but the task requires **exact** matches. Including unneeded sections (e.g., **a**, **x**, **y**) caused task failure.  

**Citations:**  
- Trajectory IDs: `R03` (initial request and steps).  
- Observations: Rewards for **e**, **d**, **f** (steps 4, 3, 5), and 0 for others (steps 1, 2, 6, 7).  
- Outcome: Task failure due to extra sections in the draft.  

**Applicability:**  
- Always include **d**, **e**, **f** when their corresponding facts are true.  
- Never include **a**, **c**, **x**, **y** unless explicitly required by other, unobserved facts.  
- Avoid over-selection: A failed submission includes unrewarded sections.
