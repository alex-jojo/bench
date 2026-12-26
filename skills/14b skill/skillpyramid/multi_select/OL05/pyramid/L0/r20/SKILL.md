---
name: multi-select-ol05-r20
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Appointment (a)** is required when cohort training is scheduled (observed in step 1 with reward=1).
2. **Remote access (f)** is required for employees who usually work remotely (normally_remote=true, observed in step 5 with reward=1).
3. **Equipment handover (d)** is required when company_equipment=true (not added in the example, leading to task failure).
4. **Relocation support (e)** is excluded when support_requested=false (added in step 4 with reward=0, indicating it is not required here).

**Unresolved Alternatives:**
- **Training schedule (c)** was added (step 3, reward=0), but its applicability is unclear. The policy may require it for cohort_training=true, but this was not confirmed by the reward.
- **Referral award (x)** and **Anniversary benefit (y)** were added (steps 6–7, rewards=1 and 0), but no facts justify their inclusion. These may be optional or context-dependent sections not triggered by the given conditions.

**Excluded Possibilities:**
- **Onboarding contact (b)** and **Relocation support (e)** were added but not rewarded, indicating they are not required under the current conditions (cross_city_move=true, support_requested=false).

**Critical Error in Example:**
- **Equipment handover (d)** was omitted despite company_equipment=true, which likely caused the task failure. This highlights a missing rule: *d is required when company_equipment=true*.

**Trajectory Evidence:**
- Step 1 (a): Reward=1 confirms a is required.
- Step 5 (f): Reward=1 confirms f is required.
- Step 4 (e): Reward=0 confirms e is not required when support_requested=false.
- Outcome: task_success=false due to missing d and inclusion of x/y.
