---
name: multi-select-ol09-r11
description: |
  Provisional Skill: Section Inclusion Based on Flags and Field Accuracy
---

### Provisional Skill: Section Inclusion Based on Flags and Field Accuracy

**Supported Rules:**
- **Section a (Position & Start Date):** Always required. Observed in all successful steps (R11: step 1, 7). Duplicate entries (R11: step 7) earn no reward, confirming **exactly one copy** is mandatory.
- **Section b (Contact Info):** Always required. Correctly included in R11 (step 2), rewarded.
- **Section c (Training Session & Date):** Required when `cohort_training` is true (R11: `cohort_training`=true). Correctly included in R11 (step 3), rewarded.
- **Section d (Handover Method & Date):** Likely required when `normally_remote` is false. In R11, `normally_remote`=true, but section d was still included. This suggests **no direct dependency** on `normally_remote`, or the rule may involve other attributes (e.g., `company_equipment`).
- **Section e (Relocation Contact & Deadline):** Likely required when `cross_city_move` is true (R11: `cross_city_move`=true). However, `support_requested`=false, and section e was included. This **does not rule out** its necessity under `cross_city_move` alone, but **leaves open** whether `support_requested` might override it.
- **Section f (Access Slot):** Required when `company_equipment`=true (R11: `company_equipment`=true). Correctly included in R11 (step 6), rewarded.

**Unresolved Alternatives:**
- **Section d:** The inclusion of section d in R11 (with `normally_remote`=true) **does not confirm** its dependency on `normally_remote` being false. Alternative explanations (e.g., `company_equipment`=true) remain possible.
- **Section e:** The presence of section e in R11 (with `support_requested`=false) **does not confirm** whether `cross_city_move` alone mandates it. Whether `support_requested` could exclude it remains untested.

**Evidence Summary:**
- **Confirmed Inclusions:** Sections a, b, c, f are required based on observed rewards and flag states.
- **Unconfirmed Inclusions:** Sections d and e may depend on untested combinations of flags (e.g., `normally_remote` and `company_equipment` for d; `support_requested` and `cross_city_move` for e).
- **Critical Error:** Duplicate sections (e.g., R11: step 7) **always fail**, regardless of correctness. **No section may be written more than once.**
