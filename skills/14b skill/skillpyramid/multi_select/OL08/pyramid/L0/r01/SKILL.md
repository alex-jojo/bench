---
name: multi-select-ol08-r01
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**
- **Sections `a` (Appointment) and `b` (Onboarding contact)** are required for all new hires, as evidenced by the reward for adding them in the trajectory. These are standard for preparing a welcome letter and establishing contact.
- **Section `d` (Equipment handover)** is required when `company_equipment` is true (as in this case), though the trajectory incorrectly awarded 0 for this step, suggesting a possible policy nuance or error in the example.
- **Section `c` (Training schedule)** was added and rewarded, but the employee is not attending cohort training. This may indicate the schedule includes non-cohort training, but the evidence is inconclusive.
- **Section `e` (Relocation support)** is excluded because `support_requested` is false, even though `cross_city_move` is true. The policy explicitly warns against assuming requirements based on section names alone.
- **Sections `x` (Referral award) and `y` (Anniversary benefit)** are unrelated to the facts and were incorrectly added, leading to task failure.

**Unresolved Alternatives:**
- The exclusion of `d` (Equipment handover) in the example despite `company_equipment` being true may reflect a policy exception or a reward misalignment. Further data is needed to confirm its required status.
- The inclusion of `c` (Training schedule) may depend on non-cohort training requirements, but the policy does not clarify this.

**Citations:**
- Trajectory `R01` shows rewards for `a`, `b`, and `x`, `y` (incorrectly), while `d` was not rewarded despite `company_equipment` being true.
- Policy emphasizes that section names do not imply requirements (e.g., `e` excluded due to `support_requested` being false).
