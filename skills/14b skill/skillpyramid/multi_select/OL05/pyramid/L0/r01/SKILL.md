---
name: multi-select-ol05-r01
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Evidence from Trajectory R01 (task_success: true):**
- **Section 'a' (position, start_date)** was included. This may be **always required** as it contains core onboarding details (position and start date), regardless of flags.
- **Section 'b' (contact_name, contact_email)** was included. This aligns with **support_requested: true** (employee requested relocation support), suggesting **support_requested = true → include section 'b'**.
- **Section 'f' (access_slot)** was included. This may correlate with **normally_remote: false** (employee works on-site), implying **normally_remote = false → include section 'f'** for in-person access arrangements.

**Unresolved Alternatives:**
- **Company_equipment: false** and **cross_city_move: false** excluded sections related to equipment or relocation (e.g., no section for relocation contact or equipment details). However, this could also depend on other untested attributes (e.g., position type).
- **Cohort_training: true** (training session and date provided in reference data) was not reflected in the draft. This may indicate that **cohort_training does not trigger a section** in this policy, or that the relevant section was omitted here.

**Rules Established:**
- ✅ **Always required**: Section 'a' (core onboarding data).
- ✅ **Conditional inclusion**: 
  - Section 'b' if **support_requested = true**.
  - Section 'f' if **normally_remote = false**.
- ❌ **Excluded**: Sections for relocation or equipment when **cross_city_move = false** and **company_equipment = false**.

**Untested Possibilities:**
- Whether **cohort_training = true** requires a section (e.g., training details).
- Whether **normally_remote = true** excludes section 'f' (access slot). 

This skill applies to the current instance but requires further validation across episodes.
