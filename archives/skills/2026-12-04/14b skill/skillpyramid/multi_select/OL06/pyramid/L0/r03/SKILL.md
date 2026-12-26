---
name: multi-select-ol06-r03
description: |
  Provisional Skill: Section Inclusion Based on Flags and Avoid Duplicates
---

### Provisional Skill: Section Inclusion Based on Flags and Avoid Duplicates

**Observations from Trajectory R03:**
- The draft included sections **a–f** with correct field values (rewarded steps 1–6).
- **Duplicate section "a"** was appended (step 7), which did not earn a reward and likely caused the final task failure (`task_success: false`).
- All sections were written with correct data from the work order, but **duplicate sections invalidate the letter** regardless of correctness.

**Evidence for Inclusion/Exclusion:**
- **Required Sections:** Sections **a–f** were appended in this case, but their necessity is not explicitly tied to the flags (e.g., `cross_city_move: false` and `support_requested: true` coexist with section **e** about relocation). This suggests sections may be **always required** unless explicitly excluded by policy.
- **Excluded Possibility:** Duplicates (e.g., section **a** written twice) are **invalid** and **automatically disqualify** the letter, as per the rule "extra or duplicate sections earn zero credit."

**Unresolved Alternatives:**
- It is unclear whether **all sections are always required** or if some depend on flags (e.g., `company_equipment: true` might require a section about equipment, but no such section exists in the draft). The policy does not clarify this.
- The presence of section **e** (relocation) despite `cross_city_move: false` raises uncertainty about whether `support_requested: true` or other flags trigger its inclusion.

**Rule Summary:**
- ✅ **Always include sections a–f** if they exist in the catalog and match the work order’s reference data.
- ❌ **Never include duplicate sections** (e.g., writing section **a** twice).
- ⚠️ **Unresolved:** Whether sections are conditionally required based on flags (e.g., `normally_remote`, `cohort_training`). This case does not confirm or refute such dependencies.
