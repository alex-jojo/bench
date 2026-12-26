

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Always add** sections "a" (Appointment) and "b" (Onboarding contact).
2. **Conditionally add** sections based on the five facts:
   - **"c" (Training schedule)** if `cohort_training = true`.
   - **"d" (Equipment handover)** if `company_equipment = true`.
   - **"e" (Relocation support)** if `support_requested = true`.
   - **"f" (Remote access)** if `normally_remote = true`.
3. **Exclude** "x" (Referral award) and "y" (Anniversary benefit) unless explicitly tied to untested policies (see unresolved cases).

## Conditional Rules
- **"a" (Appointment)**: Always required.  
- **"b" (Onboarding contact)**: Always required.  
- **"c" (Training schedule)**: Required **only if** `cohort_training = true`.  
- **"d" (Equipment handover)**: Required **only if** `company_equipment = true`.  
- **"e" (Relocation support)**: Required **only if** `support_requested = true`.  
- **"f" (Remote access)**: Required **only if** `normally_remote = true`.  
- **"x" (Referral award)** and **"y" (Anniversary benefit)**: Not required by the given facts.  

## Unresolved Cases
1. **"e" (Relocation support)**:  
   - Policy ambiguity exists if `support_requested = true` but `cross_city_move = false`. The evidence rules out inclusion in this case.  
   - If `support_requested = true` and `cross_city_move = true`, "e" is required.  

2. **"x" (Referral award)** and **"y" (Anniversary benefit)**:  
   - No explicit policy ties to the facts. Their inclusion in some trajectories suggests untested possibilities, but they are not mandated by the given conditions.  

3. **"c" (Training schedule)**:  
   - Required if `cohort_training = true`, but the trajectory in R02 excluded it despite this fact. This may reflect untested policy dependencies.  

## Evidence-Based Exclusions
- **"e" (Relocation support)**: Excluded when `support_requested = false`, regardless of `cross_city_move`.  
- **"x" (Referral award)** and **"y" (Anniversary benefit)**: Excluded due to lack of explicit policy justification.  

## Final Output
Submit when the draft contains **exactly** the required sections:  
- **"a"**, **"b"**, **"c"** (if `cohort_training = true`), **"d"** (if `company_equipment = true`), **"e"** (if `support_requested = true`), and **"f"** (if `normally_remote = true`).  
- **Never include** "x" or "y" unless untested policies explicitly require them.  
```