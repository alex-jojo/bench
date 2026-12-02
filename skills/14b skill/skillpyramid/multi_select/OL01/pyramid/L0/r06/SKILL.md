---
name: multi-select-ol01-r06
description: |
  Provisional Skill: Section Inclusion Based on Employee Flags
---

### Provisional Skill: Section Inclusion Based on Employee Flags

**Observations from Trajectory R06:**
- The draft included sections **a, b, c, f, x** but failed the task.
- The work order flags: `cross_city_move = true`, `normally_remote = true`, `cohort_training = true`, `company_equipment = false`, `support_requested = false`.
- Section **x** (referral code) was written with the correct value but earned **0 reward**, suggesting it was **unrequired** in this context.
- No sections related to **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) were included, despite `cross_city_move = true`.

**Established Rules:**
1. **Section x (referral code)** is **not required** when `normally_remote = true` (evidence: reward = 0 for x in this case).
2. **Relocation-related sections** (e.g., `relocation_contact`, `relocation_deadline`) are **required** when `cross_city_move = true` (evidence: missing these sections likely caused the failure).
3. Sections **a, b, c, f** (position/start date, contact info, training details, access slot) were rewarded, indicating they are **always required** regardless of flags.

**Unresolved Alternatives:**
- The policy might require **multiple sections** for `cross_city_move = true` (e.g., both relocation contact and deadline), but the catalog’s exact mapping is unclear.
- The exclusion of **company_equipment = false** (no equipment section) was correct, but confirmation requires testing other episodes with this flag.

**Conclusion:**
Include sections **a, b, c, f** always. Exclude **x** when `normally_remote = true`. Add **relocation-specific sections** when `cross_city_move = true`. Avoid untested sections (e.g., x in this case).
