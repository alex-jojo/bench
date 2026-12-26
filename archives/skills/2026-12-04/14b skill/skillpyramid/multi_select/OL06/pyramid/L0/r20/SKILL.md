---
name: multi-select-ol06-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Established Rules from Observations (Trajectory R20):**
1. **Sections a and b are always required**  
   - Section `a` (position, start date) and `b` (contact name, email) were included in the successful draft regardless of flags. These appear to be **always required** based on the task's success with these sections present.

2. **Section e is included when `support_requested` is true**  
   - In this case, `support_requested: true` triggered the inclusion of section `e` (relocation contact, deadline). This suggests a **conditional requirement** for section `e` based on `support_requested`.

3. **Section f is included when `normally_remote` is false**  
   - With `normally_remote: false`, section `f` (access slot) was added. This implies a **conditional requirement** for section `f` based on `normally_remote`.

---

**Unresolved Alternatives and Untested Possibilities:**
- **Other attributes may influence section inclusion**:  
  - The presence of `cross_city_move: false` and `company_equipment: false` in this case does not rule out their potential relevance to other sections (e.g., `company_equipment` might affect equipment-related sections not present here).  
  - No evidence links `cohort_training: true` to any section in this instance, though it may influence other sections in untested scenarios.

- **No exclusions confirmed**:  
  - The absence of sections like training details (e.g., `training_session`, `training_date`) or equipment-related sections cannot be ruled out as always unnecessary. These may depend on other attributes or policies not observed here.

---

**Applicability Notes:**  
- This skill applies to tasks with similar work orders where `support_requested` and `normally_remote` are known.  
- **Do not assume** that `cross_city_move` or `company_equipment` affect sections `e` or `f` based on this single example.  
- Always verify with the reference sheet and work order flags for other cases.
