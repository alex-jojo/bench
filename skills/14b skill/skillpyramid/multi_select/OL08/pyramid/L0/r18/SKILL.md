---
name: multi-select-ol08-r18
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**
- **Relocation support (e)** is required when `support_requested` is true (observed in R18, step 3, reward=1).
- **Equipment handover (d)** is required when `company_equipment` is true (observed in R18, step 2, reward=0; no reward implies it was correct but not a new addition).
- **Remote access (f)** is required when `normally_remote` is true (observed in R18, step 4, reward=0).
- **Appointment (a)** is required for all onboarding tasks (observed in R18, step 1, reward=1).

**Unresolved Alternatives:**
- **Referral award (x)** and **Anniversary benefit (y)** were added in R18 but are not triggered by any of the five facts. Their inclusion led to task failure, indicating they are **not required** under the policy (R18 outcome: `task_success=false` despite rewards for x and y).

**Excluded Possibilities:**
- Sections not tied to the five facts (e.g., `b`, `c`, `x`, `y`) are **never required** unless explicitly stated in the policy (which they are not here).

**Applicability:**
- Only sections directly tied to the five facts (`a`, `d`, `e`, `f`) are required. Extra sections (e.g., `x`, `y`) are invalid and must be excluded.
