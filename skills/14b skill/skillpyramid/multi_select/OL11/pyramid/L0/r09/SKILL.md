---
name: multi-select-ol11-r09
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Relocation Support (e)** is required when `support_requested` is true (observed in step 4, reward 0 for e—this suggests e is required but the reward may be delayed or context-dependent).
2. **Equipment Handover (d)** is required when `company_equipment` is true (not included in the draft, leading to task failure despite 4 process points).
3. **Appointment (a)** is likely always required (reward 1 in step 1).
4. **Training Schedule (c)** may be conditionally required (added in step 3 with reward 1, but `cohort_training` is false—this may indicate a policy mismatch or alternative logic).

**Unresolved Cases:**
- **Onboarding Contact (b)** and **Remote Access (f)** were added but did not trigger rewards, suggesting they may not be required here (though `normally_remote` is false, which might rule out f).
- **Referral Award (x)** and **Anniversary Benefit (y)** were added unnecessarily, leading to task failure (task_success: false).

**Excluded Possibilities:**
- Sections unrelated to the facts (e.g., x, y) are ruled out for this case.
- **Training Schedule (c)** may not be required when `cohort_training` is false, but this remains unresolved due to the reward for c.

**Observations:**
- The draft lacked **d** (Equipment handover) despite `company_equipment` being true, which likely caused the failure.
- Adding irrelevant sections (x, y) is discouraged as they invalidate the task. 

**Trajectory Evidence:**
- Step 4 (e added): `support_requested` true → e included (but reward 0).
- Step 5 (f added): `normally_remote` false → f likely irrelevant.
- Outcome: Missing d and excess sections (x, y) caused task failure.
