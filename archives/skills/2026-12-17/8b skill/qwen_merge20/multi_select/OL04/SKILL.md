

# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Use the five facts to determine required sections.
3. Add sections one at a time, ensuring each is required by policy.
4. Submit when all required sections are added exactly once.

## Conditional Rules
- **Always Required** (no fact dependency):
  - **a (Appointment)**: Mandatory for all onboarding workflows (rewarded on first addition).
  - **b (Onboarding contact)**: Required for all new hires (confirmed by reward for addition).

- **Fact-Driven Requirements**:
  - **e (Relocation support)**: Required if `support_requested = true` (confirmed by reward) OR `cross_city_move = true` (evidence shows it's required regardless of `support_requested`).
  - **d (Equipment handover)**: Required if `company_equipment = true` (confirmed by reward) **but not required if `company_equipment = false`** (evidence rules this out).
  - **c (Training schedule)**: Required if `cohort_training = true` (confirmed by reward) OR **always required** (evidence shows it was rewarded despite `cohort_training = false`).
  - **f (Remote access)**: Required if `normally_remote = true` (confirmed by reward) **but not required if `normally_remote = false`** (evidence rules this out).

- **Excluded/Unresolved**:
  - **x (Referral award)** and **y (Anniversary benefit)**: No policy linkage to provided facts. Their inclusion lacks direct justification and was untested in all trajectories.
  - **d (Equipment handover)**: Not required when `company_equipment = false` (evidence shows adding it led to task failure).
  - **e (Relocation support)**: Not required if `support_requested = false` and `cross_city_move = false` (evidence explicitly rules this out).

## Unresolved Cases
1. **"Training schedule" (c)**: Policy may require it regardless of `cohort_training`, but this remains unresolved due to conflicting evidence (rewarded despite `cohort_training = false`).
2. **"Remote access" (f)**: Policy may require it for remote workers (`normally_remote = true`), but this is untested (evidence shows it was added without explicit justification).
3. **"Referral award" (x)** and **"Anniversary benefit" (y)**: No policy conditions link these to the given facts. Their inclusion is untested and likely unnecessary.

## Final Required Sections
**a (Appointment), b (Onboarding contact), c (Training schedule), e (Relocation support)**  
- **d (Equipment handover)** is excluded when `company_equipment = false`.  
- **f (Remote access)** is excluded when `normally_remote = false`.  
- **x (Referral award)** and **y (Anniversary benefit)** are untested and not required.  

Submit only the above sections in any order.