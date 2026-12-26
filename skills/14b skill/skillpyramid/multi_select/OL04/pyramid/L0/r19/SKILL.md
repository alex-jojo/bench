---
name: multi-select-ol04-r19
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Section "c" (Training schedule)** is required when `cohort_training = true`. The trajectory shows this was **missing** in the draft, leading to task failure. The employee attended cohort training, so **c must be included**.
2. **Section "e" (Relocation support)** is required when `cross_city_move = true`, **regardless of** `support_requested`. The reward for adding "e" was 1, confirming its inclusion despite no support request.
3. **Section "d" (Equipment handover)** is **excluded** when `company_equipment = false`. The user added "d" (reward 1), but this was likely incorrect; the evidence rules it out.
4. **Section "f" (Remote access)** is **not required** when `normally_remote = true`. The reward for adding "f" was 0, indicating it was unneeded.
5. **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are **excluded** for new hires with no mention of referrals or tenure. Their addition earned no reward.

**Unresolved Alternatives:**
- Whether `support_requested = false` **excludes** "e" (Relocation support) if the policy ties it to explicit requests. The reward for "e" suggests it is required by `cross_city_move` alone, but this is not definitively confirmed.

**Citations:**
- Missing "c" in the draft (trajectory IDs: all steps) caused task failure.
- "d" and "f" were added but excluded by facts (`company_equipment = false`, `normally_remote = true`).
- "x" and "y" were added but not rewarded, indicating exclusion. 

**Application:** Always include "a", "b", "c", "e" when `cross_city_move = true` and `cohort_training = true`. Exclude "d", "f", "x", "y" under these conditions.
