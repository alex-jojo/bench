---
name: multi-select-ol12-r02
description: |
  Provisional Skill: Section Inclusion Based on Employee Attributes
---

### Provisional Skill: Section Inclusion Based on Employee Attributes

**Observations from Trajectory R02:**
- Sections **a (position/start_date)**, **b (contact details)**, **c (training info)**, **e (relocation support)**, and **f (access slot)** were included in the draft. Section **x (referral code)** was also added.
- The task failed (`task_success: false`), despite correct values for most sections. The `reward` for section **x** was **0**, indicating it was **not required** under the policy.
- The work order flags: `cohort_training: true`, `cross_city_move: true`, `support_requested: true`, `normally_remote: true`.

**Inclusion Rules Established:**
1. **Always Required Sections** (based on successful rewards and policy):
   - **a**: Contains position and start date (core onboarding details).
   - **b**: Contact information (universal for all employees).
   - **c**: Training session/date (required if `cohort_training: true`).
   - **e**: Relocation details (required if `cross_city_move: true` **and** `support_requested: true`).
   - **f**: Access slot (required if `normally_remote: true`).

2. **Never Required Sections** (evidence from reward=0 and task failure):
   - **x**: Referral code is **not required** unless explicitly stated in the work order (not present here).

**Unresolved Alternatives:**
- The policy does not clarify whether **section f** (access slot) is required **only** when `normally_remote: true` or if it applies to all employees. This could be tested by observing cases where `normally_remote: false`.
- The inclusion of **section x** might be context-dependent (e.g., if a referral exists but is not listed in the work order). However, the evidence here rules out its necessity in this case.

**Conclusion:**  
Sections are included based on explicit flags (`cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`) and universal requirements (position, contact, training). Section **x** is excluded here due to lack of supporting evidence. Future tasks should omit sections not tied to the five attributes or explicitly listed in the work order.
