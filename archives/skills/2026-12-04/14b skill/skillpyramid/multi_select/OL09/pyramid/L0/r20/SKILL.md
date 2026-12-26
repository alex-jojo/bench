---
name: multi-select-ol09-r20
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Sections `a` and `b` are always required** regardless of employee attributes.  
   - *Evidence:* In trajectory `R20`, sections `a` (position/start date) and `b` (contact info) were correctly written and rewarded (`reward:1`). Task failure did not negate their inclusion.

2. **Section `f` (access slot) is conditionally required**, but **only if the access_slot field matches the reference exactly**.  
   - *Evidence:* In `R20`, section `f` was written with an incorrect date (`2028-07-17` vs. reference `2027-06-14`), resulting in `reward:0`. This suggests the system enforces strict value matching for this section.

3. **Sections related to relocation support (e.g., `relocation_contact`, `relocation_deadline`) are not included in this case** despite `support_requested: true`.  
   - *Evidence:* The final draft in `R20` omitted these fields, and task failure may indicate missing required sections. However, no explicit rule links `support_requested` to section inclusion here.

**Unresolved Alternatives:**
- Whether `support_requested: true` requires additional sections (e.g., relocation details) remains untested. The evidence does not confirm inclusion or exclusion of such sections in this scenario.
- The conditional requirement for section `f` may depend on other attributes (e.g., `normally_remote: true`), but this is not explicitly validated here. The access_slot field’s relevance to `normally_remote` or `training_date` is unresolved.

**Conclusion:**  
Always include sections `a` and `b`. For section `f`, verify the access_slot date matches the reference. Further data is needed to determine rules for `support_requested` and other conditional sections.
