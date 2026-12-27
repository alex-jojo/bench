

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft array for section IDs.
2. **Check each fact** against the policy and catalog entries to determine required sections.
3. **Add sections** to the draft only if the policy explicitly mandates them based on the facts.
4. **Submit** the draft when it contains all required sections exactly once.

## Conditional Rules
### Required Sections
- **`c` (Training schedule)**: Add if `cohort_training = true`.  
- **`e` (Relocation support)**: Add if `support_requested = true`.  
- **`d` (Equipment handover)**: Add if `company_equipment = true`.  
- **`f` (Remote access)**: Add if `normally_remote = true`.  
- **`a` (Appointment)**: Add if `cross_city_move = true` (even if `support_requested = false`).  

### Exclusions
- **`d` (Equipment handover)**: Do **not** add if `company_equipment = false`.  
- **`e` (Relocation support)**: Do **not** add if `support_requested = false`.  
- **`f` (Remote access)**: Do **not** add if `normally_remote = false` and `company_equipment = false`.  

### Unresolved Cases
- **`b` (Onboarding contact)**: Not explicitly required by facts or policy.  
- **`x` (Referral award)**: Not required by facts.  
- **`y` (Anniversary benefit)**: Not required by facts.  

## Policy Notes
- Section names **do not guarantee** applicability. Always verify against facts and policy.
- **`d` (Equipment handover)** may be required even if `company_equipment = false` under policy ambiguities.
- **`f` (Remote access)** may be required regardless of `normally_remote` if `company_equipment = true`.

## Unresolved Conflicts
- **`e` (Relocation support)**: Required if `support_requested = true` (confirmed), but may be excluded if `cross_city_move = false` (conflicting evidence).  
- **`d` (Equipment handover)**: Required if `company_equipment = true` (confirmed), but may be excluded if `company_equipment = false` (policy ambiguity).  
- **`f` (Remote access)**: Required if `normally_remote = true` (confirmed), but may be excluded if `normally_remote = false` and `company_equipment = false` (conflicting evidence).

## Final Notes
- Only add sections **explicitly required** by the facts and policy.  
- Avoid adding sections like `x` or `y` without clear evidence.  
- Submit only when the draft contains all required sections exactly once.
```