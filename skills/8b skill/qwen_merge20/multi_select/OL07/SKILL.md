

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Initialize an empty draft.
2. Add sections based on the following conditional rules in order.
3. Submit when all required sections are added exactly once.

## Conditional Rules
1. **Always add "a" (Appointment)**  
   - Required for all onboarding workflows.  
   - *Evidence:* Consistently included in successful trajectories (R02, R04, R07, R10, R12, R13, R15, R17, R19, R20).

2. **Always add "b" (Onboarding contact)**  
   - Mandatory for all new hires.  
   - *Evidence:* Required in R04, R07, R17, R19.

3. **Add "e" (Relocation support) if `support_requested = true`**  
   - Required when the employee explicitly requested relocation support.  
   - *Evidence:* Confirmed in R02, R07, R10, R11, R12, R13, R15, R18, R20.

4. **Add "d" (Equipment handover) if `company_equipment = true`**  
   - Required when the company issues equipment.  
   - *Evidence:* Validated in R01, R02, R03, R04, R07, R10, R12, R13, R20.

5. **Add "f" (Remote access) if `normally_remote = true`**  
   - Required for employees who work remotely.  
   - *Evidence:* Supported in R02, R05, R10, R12, R13, R15, R17, R20.

6. **Add "c" (Training schedule) if `cohort_training = true`**  
   - Required when the employee attends cohort training.  
   - *Evidence:* Confirmed in R01, R02, R03, R05, R07, R10, R11, R13, R15, R17, R20.

## Excluded Sections
- **Do not add "x" (Referral award)** or **"y" (Anniversary benefit)**  
  - No explicit policy or fact triggers these sections.  
  - *Evidence:* Untested and not required based on given facts (R01, R02, R03, R04, R05, R07, R08, R10, R11, R15, R16, R17, R18, R19, R20).

## Unresolved Cases
- **Conflict between "f" and `normally_remote = false`**:  
  - If `normally_remote = false`, "f" is not required.  
  - *Evidence:* Some trajectories incorrectly added "f" when `normally_remote = false` (R12, R15). This may indicate policy ambiguity.

- **Overlap between "c" and `cross_city_move = true`**:  
  - "c" is required if `cohort_training = true`, regardless of `cross_city_move`.  
  - *Evidence:* R17 suggests "c" is required for cross-city moves, but this conflicts with R01, R03, R15, etc., where "c" is excluded when `cohort_training = false`.

- **Policy for "x" and "y"**:  
  - These sections are not required based on the given facts but were added in some trajectories.  
  - *Evidence:* Unresolved whether they depend on unobserved conditions (e.g., company-specific policies).

## Final Notes
- Always prioritize the five facts (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`).  
- If a section is added but not rewarded, it may be unneeded or an error.  
- Submit only when all required sections are added exactly once.
```