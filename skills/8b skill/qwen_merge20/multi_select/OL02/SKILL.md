

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Check all five facts** in the work order.
2. **Apply the conditional rules** in order of precedence.
3. **Add the required section IDs** to the draft.
4. **Submit** when all required sections are added exactly once.

## Conditional Rules
- **Section "a" (Appointment)** is **always required**.
- **Section "b" (Onboarding contact)** is **always required**.
- **Section "c" (Training schedule)** is required **if** `cohort_training = true`.
- **Section "d" (Equipment handover)** is required **if** `company_equipment = true` **and** `cross_city_move = true`.
- **Section "e" (Relocation support)** is required **if** `support_requested = true` **and** `cross_city_move = true`.
- **Section "f" (Remote access)** is required **if** `normally_remote = true`.

## Unresolved Cases
- **Section "d"** may be excluded if `cross_city_move = false` despite `company_equipment = true` (no explicit policy resolution).
- **Section "e"** may be excluded if `cross_city_move = false` despite `support_requested = true` (no explicit policy resolution).
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are **not required** based on the five facts. Their inclusion in some trajectories reflects untested policies or errors.

## Precedence
- Always prioritize **"a"** and **"b"** as mandatory.
- **"c"**, **"d"**, **"e"**, and **"f"** depend on their respective facts.
- **"x"** and **"y"** are excluded unless explicitly tied to unobserved conditions.

## Example Workflow
1. Add **"a"** (Appointment) and **"b"** (Onboarding contact) first.
2. If `cohort_training = true`, add **"c"**.
3. If `company_equipment = true` and `cross_city_move = true`, add **"d"**.
4. If `support_requested = true` and `cross_city_move = true`, add **"e"**.
5. If `normally_remote = true`, add **"f"**.
6. Submit when all required sections are added.

## Notes
- **Do not add** "x" or "y" unless explicitly required by untested policies.
- **Avoid duplicates** or missing sections; submission fails if conditions are unmet.
```