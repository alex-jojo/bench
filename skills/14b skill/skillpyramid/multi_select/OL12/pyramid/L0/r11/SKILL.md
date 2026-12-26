---
name: multi-select-ol12-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1:** *Appointment (a) is required when a new employee starts.*  
- **Evidence:** `add_section("a")` was rewarded (observation.reward = 1) in the first step. This aligns with the initial request to prepare a welcome letter, which inherently requires an appointment section.

**Rule 2:** *Training schedule (c) is required if the employee attends cohort training.*  
- **Evidence:** The initial request explicitly states the employee will attend cohort training (`cohort_training = true`). The draft did **not** include `c`, and the task failed, suggesting this section is required under this condition.

**Rule 3:** *Equipment handover (d) is required if the company issues equipment.*  
- **Evidence:** The initial request states `company_equipment = true`, but `d` was not added. The task failure implies `d` is required when `company_equipment` is true.

**Rule 4:** *Relocation support (e) is not required if the employee is not moving cities.*  
- **Evidence:** `cross_city_move = false` (employee stays in the same city). Adding `e` in the trajectory yielded no reward (observation.reward = 0), and the task failed, indicating `e` is not required in this context despite the employee requesting support.

**Unresolved Alternatives:**  
- **Referral award (x):** Added in the trajectory (`observation.reward = 1`), but the task still failed. This suggests `x` is **not** a required section in this case, though its inclusion may be conditionally valid under other policies not tested here.  
- **Remote access (f) or Anniversary benefit (y):** Not tested in this trajectory, so their applicability remains unknown.  

**Conclusion:**  
Include `a`, `c`, and `d` when `cohort_training`, `company_equipment`, and the presence of a new employee are confirmed. Exclude `e` if `cross_city_move = false`. Avoid untested sections like `x` unless additional evidence confirms their necessity.  

**Trajectory IDs Cited:** R11 (steps 1–4, outcome).
