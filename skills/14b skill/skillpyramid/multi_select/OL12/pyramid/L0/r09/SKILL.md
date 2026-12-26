---
name: multi-select-ol12-r09
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability:**

1. **Relocation Support (Section e)** is required when `support_requested` is **true**, regardless of `cross_city_move`.  
   - *Evidence*: The employee explicitly requested relocation support (`support_requested = true`), but section **e** was **not added** in the example. This omission likely caused the task failure.  
   - *Observation*: In the trajectory, `support_requested = true` but `e` was excluded, leading to an incomplete draft.

2. **Remote Access (Section f)** is required when `normally_remote` is **true**.  
   - *Evidence*: The employee usually works remotely (`normally_remote = true`), but section **f** was **not added** in the example.  
   - *Observation*: The absence of `f` in the draft suggests an unresolved alternative, as the policy may mandate `f` for remote workers.

3. **Equipment Handover (Section d)** is **not required** when `company_equipment` is **false**.  
   - *Evidence*: The company does not issue equipment (`company_equipment = false`), yet section **d** was added in the example.  
   - *Observation*: This inclusion was untested and likely incorrect, as the policy may exclude `d` when no equipment is issued.

4. **Training Schedule (Section c)** is required when `cohort_training` is **true**.  
   - *Evidence*: The employee attends cohort training (`cohort_training = true`), and section **c** was correctly added.  
   - *Observation*: This was a rewarded step, confirming its validity.

5. **Referral Award (Section x)** and **Anniversary Benefit (Section y)** are **untested** in this context.  
   - *Observation*: These sections were added but are not directly tied to the provided facts. Their inclusion may be policy-dependent or unrelated to the current task.

**Unresolved Alternatives:**  
- The policy does not explicitly link `normally_remote` to `f` or `support_requested` to `e`, but the example’s failure suggests these associations are critical.  
- Sections like `x` and `y` may depend on unstated conditions (e.g., prior referrals, anniversary dates), which were not evaluated here.

**Cited Trajectory IDs and Observations:**  
- *Step 1*: `add_section("a")` rewarded (1 point) — `Appointment` (section a) may be a mandatory first step.  
- *Step 4*: `add_section("x")` rewarded (1 point) — `Referral award` (section x) was untested but accepted.  
- *Outcome*: `task_success = false` due to missing `e` and `f`, despite including `d` (which may be invalid).  

**Conclusion:**  
Always include **e** if `support_requested = true`, **f** if `normally_remote = true`, and exclude **d** if `company_equipment = false`. Test other sections only if policy explicitly links them to the facts.
