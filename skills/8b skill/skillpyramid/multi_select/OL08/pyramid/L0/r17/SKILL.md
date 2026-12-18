---
name: multi-select-ol08-r17
description: |
  Skill: Onboarding Section Selection Rules
---

### Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Appointment (a)** is always required for onboarding, regardless of other conditions.
2. **Equipment handover (d)** is required when `company_equipment` is true (confirmed by the trajectory's reward for adding "d").
3. **Relocation support (e)** is **not required** if `cross_city_move` and `support_requested` are both false (as in this case), despite the trajectory including it. This suggests a potential policy ambiguity or error in the example.
4. **Training schedule (c)** is required when `cohort_training` is true, but the trajectory omitted it, indicating a possible oversight or untested policy dependency.

**Unresolved Alternatives:**
- **Referral award (x)** and **Anniversary benefit (y)** were added without clear policy justification. Their inclusion may depend on untested conditions (e.g., referral activity or anniversary milestones), which are not addressed in the provided facts.

**Evidence:**
- The trajectory rewarded "a", "d", and "e" but omitted "c", while "x" and "y" were added without explicit rules. The outcome labeled the draft as correct, but this may reflect a policy gap or unverified assumptions. 

**Conclusion:**  
The trajectory includes sections that align with some rules (a, d) but includes others (e, x, y) that lack explicit policy support. The omission of "c" (training schedule) contradicts the stated `cohort_training` fact, highlighting a potential inconsistency in the policy application.
