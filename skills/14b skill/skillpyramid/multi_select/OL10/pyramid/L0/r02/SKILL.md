---
name: multi-select-ol10-r02
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When an employee starts on a specific date, requests relocation support (`support_requested = true`), is issued company equipment (`company_equipment = true`), and does not attend cohort training (`cohort_training = false`), the required sections are **Appointment (a)**, **Training schedule (c)**, and **Referral award (x)**.  

**Observations:**  
- **Inclusion:**  
  - `Appointment (a)` is required for onboarding a new employee with a defined start date.  
  - `Training schedule (c)` is added despite `cohort_training = false`, suggesting it may be part of a broader onboarding process (e.g., non-cohort training).  
  - `Referral award (x)` is included even though the request explicitly mentions relocation support (`support_requested = true`), indicating that the policy does not directly map `support_requested` to **Relocation support (e)**.  

- **Exclusion:**  
  - **Relocation support (e)** is not added, despite `support_requested = true`. This rules out a direct dependency between `support_requested` and section `e`.  
  - **Remote access (f)** and **Anniversary benefit (y)** are not tested in this case.  

- **Unresolved Alternatives:**  
  - The inclusion of **Referral award (x)** may depend on other unobserved factors (e.g., a hidden policy rule or a misalignment between section names and their triggers).  
  - The role of `normally_remote = true` and `cross_city_move = false` in selecting sections remains untested.  

**Trajectory Evidence:**  
- Episode `R02` confirms that sections `a`, `c`, and `x` were rewarded and submitted successfully.  
- The absence of `e` despite `support_requested = true` invalidates assumptions about direct mappings between facts and section names.  

**Applicability:**  
This rule applies to onboarding requests with a defined start date, issued equipment, and relocation support requests. Alternative explanations (e.g., `x` being a default section) must be tested in other cases.
