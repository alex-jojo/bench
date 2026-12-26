---
name: multi-select-ol10-r19
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
- **Relocation Support (e)** is required if `support_requested = true` (regardless of `cross_city_move`). The employee explicitly requested relocation support, so **e** must be included.
- **Equipment Handover (d)** is required if `company_equipment = true`. The company issues equipment, so **d** must be included.
- **Appointment (a)** and **Onboarding Contact (b)** are standard sections required for all onboarding workflows.
- **Training Schedule (c)** is not required when `cohort_training = false` (employee does not attend training).
- **Remote Access (f)** is not required when `normally_remote = false` (employee works on-site).

**Unresolved Alternatives:**
- The inclusion of **Referral Award (x)** and **Anniversary Benefit (y)** in the example is unsupported by the given facts. These sections are unrelated to the employee’s relocation status, equipment issuance, or training participation.

**Evidence from Trajectory R19:**
- The draft included **a, b, c, f, x, y** but excluded **d** and **e**, leading to `task_success = false`. The correct sections should be **a, b, d, e**.
- `support_requested = true` (relocation support required) and `company_equipment = true` (equipment handover required) were not reflected in the final draft.

**Conclusion:**
Always include **a, b, d, e** when `support_requested` and `company_equipment` are true. Exclude **c** and **f** when `cohort_training` and `normally_remote` are false. Avoid adding **x** or **y** unless explicitly tied to referral or anniversary policies.
