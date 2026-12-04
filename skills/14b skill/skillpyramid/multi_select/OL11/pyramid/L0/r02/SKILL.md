---
name: multi-select-ol11-r02
description: |
  Provisional Skill: Referral Code Section Inclusion
---

### Provisional Skill: Referral Code Section Inclusion

**Observations from Trajectory R02:**
- The `referral_code` section (ID: x) was written with correct field values (`REF-3410`), but the step reward was **0**, indicating it was **not required** in this case.
- The task failed (`task_success: false`), despite all other sections (a, b, d, e, f) being correctly written and rewarded.

**Rule Application:**
- **Excluded Case:** The `referral_code` section is **not required** when `normally_remote` is **true** (as in this case). This is inferred from the reward of 0 for including it, despite correct data.
- **Unresolved Alternative:** The policy might require `referral_code` under other conditions (e.g., if `support_requested` is true or `cross_city_move` is true). This case does not rule out such possibilities.

**Evidence:**
- Trajectory R02: `normally_remote: true` and `referral_code` section was written but unrewarded (`reward: 0`).
- Task failure despite correct inclusion of other sections suggests missing or incorrect sections, but no evidence directly links `referral_code` to the failure.
