---
name: multi-select-ol10-r10
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusion Rules (from trajectory R10):**
1. **Section a (Position & Start Date):** Always required.  
   - *Evidence:* Present in all successful drafts (R10).  
   - *Unresolved:* No exclusion condition observed; always included regardless of flags.

2. **Section b (Contact Info):** Always required.  
   - *Evidence:* Present in R10.  
   - *Unresolved:* No exclusion condition observed; always included regardless of flags.

3. **Section d (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Evidence:* `company_equipment: true` in R10; section d included.  
   - *Tested Exclusion:* If `company_equipment: false`, section d would be excluded (untested).

4. **Section e (Relocation Contact & Deadline):** Required if **both** `cross_city_move` and `support_requested` are true.  
   - *Evidence:* `cross_city_move: true` and `support_requested: true` in R10; section e included.  
   - *Unresolved:* If only one of these flags is true, inclusion is untested.

5. **Section f (Access Slot):** Required if a `training_session` is specified in the reference data.  
   - *Evidence:* `training_session: "TR-8031"` in R10; section f included.  
   - *Unresolved:* No direct flag links this to the five attributes; depends on reference data.

**Unresolved Alternatives:**
- **Normally_remote:** No section in R10 relates to `normally_remote: true`. Could this flag affect sections (e.g., remote onboarding steps)? Untested.  
- **Cohort_training:** `cohort_training: false` in R10, but no exclusion of sections tied to this flag. Unresolved.  

**Conclusion:**  
Sections a and b are always required. Sections d, e, and f depend on specific flag combinations or reference data fields. Unresolved cases require further testing to confirm exclusion rules or alternative triggers.
