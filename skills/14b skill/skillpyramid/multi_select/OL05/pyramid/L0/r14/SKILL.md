---
name: multi-select-ol05-r14
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Appointment (a)** is always required for new hires, as the start date is explicitly provided in the request.  
- **Referral award (x)** is included when `cross_city_move` is true (employee is moving from another city).  
- **Equipment handover (d)** is required when `normally_remote` is true (employee usually works remotely), regardless of `company_equipment` status.  
- **Training schedule (c)** is added when `cohort_training` is false (employee will not attend cohort training).  

**Evidence:**  
- In this case, `cross_city_move = true` → **x** was added.  
- `normally_remote = true` → **d** was added, despite `company_equipment = false`.  
- `cohort_training = false` → **c** was added.  
- **a** was added as part of the standard onboarding process for new hires.  

**Unresolved Alternatives:**  
- The inclusion of **d** (Equipment handover) when `company_equipment = false` remains untested. The policy might require **d** for remote employees even without issued equipment, but this is not explicitly confirmed by the reference material.  
- **c** (Training schedule) was added for `cohort_training = false`, but the policy does not explicitly link these conditions. Alternative explanations (e.g., remote work requiring a training schedule) are possible.  

**Caveats:**  
- A single example cannot establish universal rules. For instance, **d** might depend on other unobserved factors.  
- **x** and **d** are conditionally included based on specific facts, but their applicability in other scenarios (e.g., `cross_city_move = false` or `normally_remote = false`) is not tested here.  

**Trajectory IDs:**  
- **R14** (success with draft: ["a", "c", "d", "x"]).  

This skill reflects the observed patterns in this instance but preserves alternative explanations for untested conditions.
