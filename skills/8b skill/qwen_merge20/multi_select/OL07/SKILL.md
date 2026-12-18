

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Check the five facts: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. Add one section per turn based on the conditional rules below.
3. Submit when all required sections are added exactly once.

## Conditional Rules
- **Add "a" (Appointment)**: Always required for onboarding.  
- **Add "b" (Onboarding contact)**: Always required for onboarding.  
- **Add "c" (Training schedule)**: Required if `cohort_training` is true.  
- **Add "d" (Equipment handover)**: Required if `company_equipment` is true.  
- **Add "e" (Relocation support)**: Required if `support_requested` is true.  
- **Add "f" (Remote access)**: Required if `normally_remote` is true.  

## Unresolved Cases
- **Section "x" (Referral award)** and **"y" (Anniversary benefit)**:  
  - Not required under any stated conditions.  
  - Their inclusion in some trajectories led to task failure, indicating they are unneeded unless explicitly tied to unobserved policies (e.g., cross-city moves or remote work status).  
- **Conflict between "d" and "company_equipment"**:  
  - If `company_equipment` is false, "d" is not required.  
  - If `company_equipment` is true, "d" is mandatory.  
- **"f" (Remote access) ambiguity**:  
  - Required if `normally_remote` is true, but some trajectories added it despite `normally_remote` being false.  
  - Policy may allow "f" for training-related access even if `normally_remote` is false.  

## Resolved Conflicts
- **"e" (Relocation support)**:  
  - Required only if `support_requested` is true, regardless of `cross_city_move`.  
- **"c" (Training schedule)**:  
  - Required if `cohort_training` is true, even if `normally_remote` is true.  
- **"d" (Equipment handover)**:  
  - Required if `company_equipment` is true, regardless of `cross_city_move`.  

## Notes
- **Task Failure Examples**:  
  - Adding "x" or "y" without explicit policy triggers (e.g., no referral or anniversary mention) leads to failure.  
  - Duplicates or missing required sections (e.g., omitting "c" when `cohort_training` is true) also fail.  
- **Policy Limitations**:  
  - Some rules (e.g., "x" and "y") depend on unobserved conditions.  
  - Conflicts between facts (e.g., `normally_remote` and "f") require further clarification.  

## Example
For `cohort_training = true`, `company_equipment = true`, `support_requested = true`, `normally_remote = true`:  
- Required sections: **a**, **b**, **c**, **d**, **e**, **f**.  
- Unneeded sections: **x**, **y**.  
```