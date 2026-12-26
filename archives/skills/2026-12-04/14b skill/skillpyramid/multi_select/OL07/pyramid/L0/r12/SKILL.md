---
name: multi-select-ol07-r12
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Section a (Position & Start Date):** Always required. Observed in all successful steps (R12: step 1, reward 1).
- **Section b (Contact Info):** Always required. Observed in all successful steps (R12: step 2, reward 1).
- **Section c (Training Details):** Required when `cohort_training` is true. Confirmed in R12 (cohort_training: true, reward 1 for step 3).
- **Section e (Relocation Support):** Required when `support_requested` is true. Observed in R12 (support_requested: true, section e included but with incorrect data; reward 0 for step 4 due to field error).

**Applicability:**
- The inclusion of sections a, b, c, and e aligns with the flags: `cohort_training`, `support_requested`, and standard mandatory fields (position, contact, training). 
- `company_equipment` (false) and `cross_city_move` (false) did not trigger any sections in this case.

**Unresolved Alternatives:**
- **Untested Possibilities:** 
  - Whether sections for handover (e.g., "desk pickup") or access slots are required when `normally_remote` is false (as in R12, where `normally_remote` was false but no such section was included).
  - Whether `relocation_contact` is required only when `cross_city_move` is true (R12 had `cross_city_move`: false but included section e due to `support_requested`: true).
- **Evidence-Ruled-Out Cases:** 
  - Section e was included in R12 despite `cross_city_move` being false, confirming that `support_requested` alone can trigger relocation sections. 
  - Section e’s inclusion was not invalid due to `cross_city_move`, but its **field values** were incorrect (e.g., "Chris Lane" vs. "Pat North" from the reference), which caused the reward to be 0.

**Caveats:**
- A single episode (R12) cannot confirm *always* or *never* rules. For example, sections for equipment or remote work policies may be required in other cases but were absent here.
- Alternative explanations for missing sections (e.g., handover details) remain untested and require further data.
