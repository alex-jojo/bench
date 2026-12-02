

```markdown
# Onboarding Letter Section Inclusion Rules

## Application Procedure
1. **Always Include:** Sections A (Position & Start Date) and B (Contact Info) regardless of attributes.
2. **Conditional Inclusion:** Check each attribute to determine required sections:
   - **Cohort Training (`cohort_training` = true) → Include Section C (Training).**
   - **Company Equipment (`company_equipment` = true) → Include Section D (Handover).**
   - **Relocation Support (`support_requested` = true) → Include Section E (Relocation).**
   - **Normally Remote (`normally_remote` = true) → Include Section F (Access Slot).**
3. **Exclude Unneeded Sections:** Sections X (Referral Code), Y (Benefit Name), and others not tied to attributes are not required.
4. **Verify Field Accuracy:** Ensure all fields in included sections match the reference data exactly.
5. **Submit:** Call `submit()` only after all required sections are included with correct fields.

## Conditional Rules
- **Section A (Position & Start Date):** Always required.  
  - *Evidence:* Included in all successful attempts (R01–R20).  
- **Section B (Contact Info):** Always required.  
  - *Evidence:* Included in all successful attempts (R01–R20).  
- **Section C (Training):** Required if `cohort_training` is true.  
  - *Evidence:* Included in R03, R05, R07, R09, R13, R16, R19.  
- **Section D (Handover):** Required if `company_equipment` is true.  
  - *Evidence:* Included in R03, R07, R10, R14, R20.  
- **Section E (Relocation):** Required if `support_requested` is true.  
  - *Evidence:* Included in R01, R03, R05, R07, R09, R11, R13, R14, R16, R19.  
- **Section F (Access Slot):** Required if `normally_remote` is true.  
  - *Evidence:* Included in R03, R05, R07, R09, R10, R11, R13, R14, R16, R19.  
- **Section X (Referral Code):** Not required under any of the five attributes.  
  - *Evidence:* Included in R02 but rewarded 0 (task failure).  
- **Section Y (Benefit Name):** Not required.  
  - *Evidence:* Included in R05 but rewarded 0 (task failure).  

## Unresolved Cases
- **Section F (Access Slot):** Conflicting evidence in R01 (normally_remote = true, but section F not included).  
- **Section D (Handover):** Conflicting conditions in R02 (cross_city_move = true, but section D omitted).  
- **Section E (Relocation):** Conflicting conditions in R02 (cross_city_move = true and support_requested = true, but section E included).  
- **Section C (Training):** Conflicting evidence in R01 (cohort_training = false, but section C omitted).  

## Notes
- **Field Accuracy:** Incorrect values (e.g., section F in R04) invalidate sections even if included.  
- **Policy Limits:** Sections depend on up to two attributes (e.g., `cross_city_move` and `support_requested` for section E).  
- **Task Success:** Requires all required sections with correct fields. Extra or incorrect sections result in failure.  
```