

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Start with an empty draft.
2. Add sections one at a time using `add_section(section)`.
3. Submit when all required sections are added exactly once.

## Conditional Rules

### Always Required
- **a (Appointment)**: Always required. Add first.  
  *Evidence:* Rewarded on first addition and included in all successful drafts.

### Dependent on Facts
- **d (Equipment handover)**: Required if `company_equipment` is **true**.  
  *Evidence:* Omitted in cases where `company_equipment = true` led to task failure.  
- **e (Relocation support)**: Required if `support_requested` is **true**.  
  *Evidence:* Omitted in cases where `support_requested = true` led to task failure.  
- **c (Training schedule)**: Required if `cohort_training` is **true**.  
  *Evidence:* Omitted in cases where `cohort_training = true` led to task failure.  
- **f (Remote access)**: Required if `normally_remote` is **true**.  
  *Evidence:* Omitted in cases where `normally_remote = true` led to task failure.

### Unresolved Cases
- **b (Onboarding contact)**:  
  *Supported by:* R03, R07, R14 (always required).  
  *Conflicting evidence:* R01 (added but unrewarded).  
  *Action:* Add if `cross_city_move = true` or `support_requested = true` (per R07), otherwise uncertain.  
- **x (Referral award)**:  
  *Supported by:* R01, R05, R13 (added in successful drafts).  
  *Unresolved:* No explicit policy link to facts. Add only if `cross_city_move = true` or `support_requested = true` (per R13).  
- **y (Anniversary benefit)**:  
  *Supported by:* R01, R05, R13 (added in successful drafts).  
  *Unresolved:* No explicit policy link to facts. Add only if start date aligns with anniversary (per R13).  

### Exceptions
- **d (Equipment handover)**:  
  *Uncertain:* Added in cases where `company_equipment = false` (R01, R05), but no policy justification.  
- **e (Relocation support)**:  
  *Excluded:* Omitted when `support_requested = false` (R01, R05).  

## Unresolved Alternatives
- **b (Onboarding contact)**: Required for all workflows?  
- **x (Referral award)**: Linked to relocation or default inclusion?  
- **y (Anniversary benefit)**: Tied to start date or tenure?  
- **d (Equipment handover)**: Required regardless of `company_equipment`?  

## Submission Criteria
- Submit when draft contains **a**, **d**, **e**, **c**, and **f** (if applicable).  
- Exclude **b**, **x**, **y** unless conditions in unresolved cases are met.  
- Fail if any required section is missing, duplicated, or omitted due to untested policies.
```