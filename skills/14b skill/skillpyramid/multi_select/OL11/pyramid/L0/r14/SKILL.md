---
name: multi-select-ol11-r14
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Sections a, b, d, e, f are required** when the work order includes `cross_city_move: true` and `support_requested: true`. These sections correspond to position/start date, contact info, handover details, relocation support, and access slot fields, which were rewarded in the trajectory (R14).
- **Section x (referral code) is not required** in this context. Its inclusion in the draft caused a reward of `0` and contributed to the overall task failure, indicating it is either conditionally excluded or irrelevant to the current policy.

**Applicability:**
- The required sections (a, b, d, e, f) align with attributes `cross_city_move: true` and `support_requested: true` in the work order. The presence of `company_equipment: true` and `cohort_training: true` may trigger other sections not tested here.
- Section x is excluded despite the work order containing a `referral_code` field, suggesting the policy does not universally require referral code sections.

**Unresolved Alternatives:**
- The policy may require section x under different attribute combinations (e.g., if `normally_remote: true` or `cohort_training: false`). This case does not test those conditions.
- Alternative explanations for section x’s exclusion include: (1) it is only required when `normally_remote: true`, or (2) it is never required. The evidence rules out universal inclusion but does not confirm conditional inclusion. 

**Cited Evidence:**
- Trajectory R14: Sections a, b, d, e, f earned rewards of `1` (correct inclusion), while section x earned `0` (incorrect inclusion). Submission with all six sections resulted in `task_success: false`.
