

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Add** the following sections in any order:  
   - `a` (Appointment)  
   - `b` (Onboarding contact)  
   - `d` (Equipment handover)  
2. **Submit** the draft once all required sections are added.  

## Conditional Rules
- **Section `a` (Appointment)** is **always required** for onboarding.  
- **Section `b` (Onboarding contact)** is **required** if `cross_city_move = true`.  
- **Section `d` (Equipment handover)** is **required** if `company_equipment = true`.  
- **Section `e` (Relocation support)** is **not required** if `support_requested = false`.  
- **Section `f` (Remote access)** is **not required** if `normally_remote = false`.  
- **Sections `x` (Referral award)** and `y` (Anniversary benefit)** are **not required** under the observed conditions.  

## Unresolved Cases
- **Section `c` (Training schedule)** is **not required** when `cohort_training = false`, as confirmed by the observed trajectory.  
- **Section `e` (Relocation support)** could be required if `cross_city_move = true` **overrides** `support_requested = false`, but this remains untested.  
- **Section `f` (Remote access)** might be required if `normally_remote = true`, but this is **not applicable** in the observed case.  

## Evidence-Based Exclusions
- **`c`**: Excluded due to `cohort_training = false`.  
- **`e`**: Excluded due to `support_requested = false` and lack of policy linkage to `cross_city_move`.  
- **`x`/`y`**: Unrelated to the observed facts and not required under the current conditions.  

## Task Success Criteria
- Submit only when the draft contains **exactly** the required sections: `a`, `b`, and `d`.  
- Any addition of `c`, `e`, `f`, `x`, or `y` will result in a failed submission.  
``` 

This skill synthesizes all conflicting rules into a clear, executable procedure while preserving distinct conditions and unresolved cases. It prioritizes evidence from the observed trajectory and explicitly excludes untested or irrelevant sections.