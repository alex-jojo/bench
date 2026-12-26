---
name: multi-select-ol03-r02
description: |
  Skill: Onboarding Section Inclusion Rules
---

### Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
- **Section a (Position & Start Date):** Always required. Observed in successful steps (R02: a, b, c, e, f rewarded with 1).
- **Section b (Contact Info):** Always required. Observed in successful steps (R02: b rewarded with 1).
- **Section c (Training Details):** Required if `cohort_training` is true (R02: cohort_training=true, c rewarded with 1).
- **Section e (Relocation Details):** Required if `cross_city_move` or `support_requested` is true (R02: both true, e rewarded with 1).
- **Section f (Access Slot):** Required if `normally_remote` is true (R02: normally_remote=true, f rewarded with 1).
- **Section x (Referral Code):** **Not required**. Attempted in R02 but rewarded 0, indicating exclusion.

**Unresolved Alternatives:**
- **Sections d (Handover) & g (Benefit Name):** Not addressed in R02. Their inclusion depends on untested conditions (e.g., `company_equipment` or benefit existence). Evidence does not rule out their necessity in other cases.

**Excluded Possibilities:**
- **Section x** is explicitly ruled out for this case (R02: reward=0).  
- **Extra sections** (e.g., x) invalidate the letter regardless of correctness.

**Applicability:**  
Use the above rules to select required sections. Avoid untested sections (d, g) unless their conditions are explicitly met. Do not include x.
