---
name: multi-select-ol01-r14
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `support_requested` is true and `cross_city_move` is false, the required sections include **Appointment (a)**, **Onboarding contact (b)**, **Equipment handover (d)**, **Remote access (f)**, **Referral award (x)**, and **Anniversary benefit (y)**.  

**Evidence:**  
- The trajectory added these sections (`a`, `b`, `d`, `f`, `x`, `y`) and achieved `task_success = true` (observation: `outcome.task_success`).  
- `support_requested = true` (employee requested relocation support), and `cross_city_move = false` (staying in the same city).  
- Sections like **Relocation support (e)** and **Training schedule (c)** were not tested in this case and remain unresolved alternatives.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `cohort_training = true` (attended training) or `normally_remote = false` (on-site work) affects the inclusion of `c` (Training schedule) or `e` (Relocation support).  
- **Ruled Out:** No evidence suggests `e` (Relocation support) is required here, despite `support_requested = true`, as the task succeeded without it.  

**Caveat:** A single example cannot establish universal rules. Alternative explanations (e.g., `d` or `f` being mandatory regardless of facts) remain plausible.
