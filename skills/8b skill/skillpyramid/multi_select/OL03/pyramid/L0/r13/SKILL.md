---
name: multi-select-ol03-r13
description: |
  **Skill:**
---

**Skill:**  
When cross_city_move is true, section **e** (Relocation support) is required regardless of support_requested status. Sections **a** (Appointment) and **b** (Onboarding contact) are always required. Section **y** (Anniversary benefit) may depend on normally_remote being true, but this remains untested due to lack of explicit policy linkage.  

**Evidence:**  
- **e** was added despite support_requested being false, aligning with cross_city_move = true (trajectory step 3).  
- **a** and **b** were added unconditionally (steps 1–2), consistent with onboarding defaults.  
- **y** was added with normally_remote = true, but no policy explicitly ties this to **y**, leaving it as an unresolved alternative.  

**Unresolved:**  
The inclusion of **y** may stem from an untested policy rule (e.g., remote workers receive anniversary benefits), but the evidence does not confirm this.

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]  
Add section **b** (Onboarding contact) unconditionally.  
When cross_city_move is true, add section **e** (Relocation support) regardless of support_requested status.  
If normally_remote is true, consider adding section **y** (Anniversary benefit) as an unresolved alternative.
