

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add sections one at a time using `add_section(section)`.
3. Submit when the draft contains all required sections exactly once.
4. Avoid adding sections not explicitly tied to the facts or policy.

## Conditional Rules
- **Appointment (a):** Always required.  
  - *Always apply.*  

- **Training schedule (c):** Required if `cohort_training` is true.  
  - *Fact: cohort_training = true → add c.*  

- **Equipment handover (d):** Required if `company_equipment` is false.  
  - *Fact: company_equipment = false → add d.*  
  - *Conflict Note:* Some sources suggest d is required when `company_equipment` is true, but this instance’s evidence (R01) confirms d is added when `company_equipment` is false.  

- **Relocation support (e):** Required if `support_requested` is true.  
  - *Fact: support_requested = true → add e.*  

- **Remote access (f):** Required if `normally_remote` is false.  
  - *Fact: normally_remote = false → add f.*  

## Unresolved Cases
- **Referral award (x):** Added in some trajectories but lacks explicit policy conditions.  
  - *Unresolved:* May depend on untested factors (e.g., employee start date, role-specific policies).  

- **Anniversary benefit (y):** Added in some trajectories but lacks explicit policy conditions.  
  - *Unresolved:* May depend on untested factors (e.g., employee start date, role-specific policies).  

## Required Sections for This Instance
- **a (Appointment)**  
- **c (Training schedule)**  
- **d (Equipment handover)**  
- **e (Relocation support)**  
- **f (Remote access)**  

## Notes
- **Conflict Resolution:** The rule for `d` (Equipment handover) is based on evidence from R01, where `company_equipment = false` and `d` was added. Other sources suggest conflicting rules, but this instance’s trajectory supports the inclusion of `d` under these conditions.  
- **Unneeded Sections:** `x` and `y` were added in some trajectories but are not tied to the facts in this instance. Avoid adding them unless further evidence confirms their policy linkage.  
- **Task Success:** Submit only when the draft contains exactly the required sections (a, c, d, e, f) in any order.  
```