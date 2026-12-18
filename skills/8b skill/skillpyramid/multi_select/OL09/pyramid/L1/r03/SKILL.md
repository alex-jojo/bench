---
name: multi-select-ol09-r03
description: |
  Onboarding Section Selection with Reused Appointment Workflow
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. [reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
2. **Onboarding contact (b)** is always included to ensure communication channels are established.
3. **Relocation support (e)** is mandatory if `support_requested` is true (confirmed here).
4. **Equipment handover (d)** is required when `company_equipment` is true (explicitly stated).
5. **Remote access (f)** is necessary if `normally_remote` is true (explicitly stated).

**Exclusions:**
- **Training schedule (c)** is excluded because `cohort_training` is false, and the policy does not mandate training sections unless explicitly required.
- **Referral award (x)** and **Anniversary benefit (y)** are not included as they are unrelated to the provided facts and not referenced in the policy.

**Unresolved Alternatives:**
- The inclusion of **Remote access (f)** depends on whether the policy explicitly ties it to `normally_remote`. While the evidence suggests it is required, the policy does not explicitly state this, leaving room for interpretation.

**Evidence Cited:**
- Trajectory step 1 (reward 1) confirms `a` is required.
- Step 5 (reward 1) validates `x` was incorrectly added, as no policy links it to the given facts.
- The final submission (task_success: false) highlights missing `d` and `f`, and inclusion of `c`, `x`, and `y` as errors. 

This skill applies when the five facts are explicitly provided, but unresolved cases may arise if policy dependencies are ambiguous.
