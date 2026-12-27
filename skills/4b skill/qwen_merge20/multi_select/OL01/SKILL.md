

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Check for specific start date**: If the employee has a specific start date (e.g., 2027-05-31), add **a (Appointment)**.
2. **Check cohort training status**: If `cohort_training = true`, add **c (Training schedule)**.
3. **Check remote work status**: If `normally_remote = true`, add **f (Remote access)**.
4. **Check relocation support request**: If `support_requested = true` and `cross_city_move = true`, add **e (Relocation support)**. If `support_requested = true` but `cross_city_move = false`, exclude **e**.
5. **Check company equipment**: If `company_equipment = true`, add **d (Equipment handover)**.
6. **Check for untested possibilities**: If no clear rule applies, add **x (Referral award)** or **y (Anniversary benefit)** only if explicitly supported by evidence.
7. **Submit** when all required sections are added exactly once.

## Conditional Rules
- **a (Appointment)**: Required if the employee has a specific start date (e.g., 2027-05-31).
- **c (Training schedule)**: Required if `cohort_training = true`. Unresolved: May be added even if `cohort_training = false` (e.g., for non-cohort training).
- **f (Remote access)**: Required if `normally_remote = true`. Excluded if `normally_remote = false` and `company_equipment = false`.
- **e (Relocation support)**: Required if `support_requested = true` and `cross_city_move = true`. Excluded if `support_requested = false` or `cross_city_move = false`.
- **d (Equipment handover)**: Required if `company_equipment = true`. Unresolved: May be excluded even if `company_equipment = true` (e.g., if no handover is needed).
- **x (Referral award)**: Untested. Add only if explicitly supported by evidence (e.g., referral context).
- **y (Anniversary benefit)**: Untested. Add only if explicitly supported by evidence (e.g., anniversary).

## Unresolved Cases
- **c (Training schedule)**: May be added even if `cohort_training = false` (e.g., for non-cohort training). Policy ambiguity exists.
- **e (Relocation support)**: Conflicting evidence: excluded when `support_requested = true` but `cross_city_move = false` (e.g., R03, R04, R16, R18).
- **d (Equipment handover)**: Conflicting evidence: excluded even when `company_equipment = true` (e.g., R04, R05, R16, R18).
- **x (Referral award)** and **y (Anniversary benefit)**: Added without explicit evidence in some cases (e.g., R02, R03, R07, R14, R17).

## Policy Notes
- Sections are required based on explicit facts, not just names. For example, **f (Remote access)** is not required if `normally_remote = false` and `company_equipment = false`.
- **e (Relocation support)** is explicitly excluded if `cross_city_move = false` (e.g., R03, R04, R16, R18).
- **d (Equipment handover)** is not strictly tied to `company_equipment = true` in all cases (e.g., R04, R05, R16, R18).

## Example Workflow
1. Add **a** (Appointment) due to specific start date.
2. Add **c** (Training schedule) because `cohort_training = true`.
3. Add **f** (Remote access) because `normally_remote = true`.
4. Exclude **e** (Relocation support) because `cross_city_move = false`.
5. Add **d** (Equipment handover) because `company_equipment = true`.
6. Submit when all required sections are added exactly once.
```