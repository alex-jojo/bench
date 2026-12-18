---
name: multi-select-ol08-r13
description: |
  **Skill:**
---

**Skill:**  
When `support_requested` is true and `cross_city_move` is true, **section e ("Relocation support")** must be included. Sections **x** ("Referral award") and **y** ("Anniversary benefit") are untested possibilities not directly tied to the recorded conditions (e.g., relocation, equipment, or training). The evidence rules out **x** and **y** as unnecessary for this instance, though they might apply in other contexts.  

**Observations:**  
- **Section e** was omitted in the trajectory, leading to `task_success: false`.  
- **Sections x** and **y** were added despite no direct policy linkage to the facts (e.g., no mention of referrals or anniversary benefits).  
- **Section d** ("Equipment handover") was correctly included due to `company_equipment: true`.  

**Unresolved Alternatives:**  
- Could **x** or **y** apply in edge cases (e.g., if the employee has a referral history or is celebrating a milestone)? The evidence does not confirm this.  
- Could **f** ("Remote access") be required if the employee occasionally works remotely? The fact `normally_remote: false` suggests it is not.  

**Trajectory IDs:**  
- **Step 1 (a):** Valid (appointment required for onboarding).  
- **Step 3 (d):** Valid (equipment handover required).  
- **Step 5 (x):** Untested (no policy linkage).  
- **Step 6 (y):** Untested (no policy linkage).  
- **Step 7 (submit):** Failed due to missing **e** and inclusion of **x/y**.
