---
name: multi-select-ol02-r14
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**  
- **Appointment (a)** is required for all new hires, as it is foundational to onboarding.  
- **Remote access (f)** is included when the employee does not typically work remotely (`normally_remote = false`), ensuring on-site access setup.  
- **Referral award (x)** and **Anniversary benefit (y)** are standard inclusions for new hires, regardless of specific conditions, as part of broader onboarding protocols.  

**Applicability:**  
- The inclusion of `a` and `f` aligns with the employee’s on-site work arrangement and the need for formal onboarding documentation.  
- `x` and `y` are added universally, suggesting they are mandatory for all new hires under the policy, irrespective of individual facts.  

**Unresolved Alternatives:**  
- **Training schedule (c)** and **Relocation support (e)** were not tested in this case. While `e` might be excluded due to `support_requested = false`, `c` could be relevant given `cohort_training = true`. These remain unverified and require further evidence to confirm inclusion or exclusion.  

**Evidence:**  
- Trajectory `R14` successfully included `a`, `f`, `x`, and `y` under the given conditions (`cross_city_move = true`, `support_requested = false`, `normally_remote = false`, `company_equipment = false`, `cohort_training = true`).  
- No conflicts arose from omitting `c` or `e`, but this does not rule out their necessity in other scenarios.  

**Note:** A single example cannot establish universal rules. Further testing is needed to confirm dependencies for untested sections.
