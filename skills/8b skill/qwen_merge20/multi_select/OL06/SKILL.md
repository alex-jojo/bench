

# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add sections based on the following rules in order of priority:
   - Always required sections
   - Fact-dependent sections
   - Conditional exclusions
3. Submit only when all required sections are added exactly once.

## Conditional Rules

### Always Required
- **a (Appointment)**: Mandatory for all onboarding workflows.  
  - *Evidence*: Added first, rewarded immediately, and retained in the draft.  
  - *Precedence*: Overrides other rules when conflicts arise.

### Fact-Dependent
- **c (Training schedule)**: Required if `cohort_training = true`.  
  - *Evidence*: Added when `cohort_training` is explicitly true.  
  - *Precedence*: Applies only when the fact is true.

- **d (Equipment handover)**: Required if `company_equipment = true`.  
  - *Evidence*: Added when `company_equipment` is explicitly true.  
  - *Precedence*: Applies only when the fact is true.

- **e (Relocation support)**: Required if both `cross_city_move = true` and `support_requested = true`.  
  - *Evidence*: Added when both conditions are met, but reward contradicts in some cases.  
  - *Precedence*: Overrides other rules only when both conditions are explicitly true.

- **f (Remote access)**: Required if `normally_remote = true`.  
  - *Evidence*: Added when `normally_remote` is explicitly true.  
  - *Precedence*: Applies only when the fact is true.

### Conditional Exclusions
- **e (Relocation support)**: Excluded if `cross_city_move = false` or `support_requested = false`.  
  - *Evidence*: Reward of 0 in some cases when conditions are false.  
  - *Precedence*: Applies when the fact is false.

- **f (Remote access)**: Excluded if `normally_remote = false`.  
  - *Evidence*: Reward of 0 in some cases when conditions are false.  
  - *Precedence*: Applies when the fact is false.

## Unresolved Cases

### Relocation Support (e)
- **Conflict**: Some sources suggest `support_requested = true` alone may trigger `e`, while others require `cross_city_move = true`.  
- **Evidence**: Trajectory includes `e` when `support_requested = true` but `cross_city_move = false`, suggesting policy ambiguity.  
- **Resolution**: Requires further clarification on whether `support_requested` overrides `cross_city_move` in policy.

### Remote Access (f)
- **Conflict**: Some sources suggest `f` is required even when `normally_remote = false`.  
- **Evidence**: Reward of 1 for `f` when `normally_remote = false`, but policy may prioritize other conditions.  
- **Resolution**: Unresolved; policy may allow exceptions for onboarding workflows.

### Referral Award (x) and Anniversary Benefit (y)
- **Excluded**: No explicit policy link to any facts.  
- **Evidence**: Added in some trajectories but not tied to any conditions.  
- **Resolution**: Considered untested possibilities; avoid adding without explicit policy justification.

## Final Required Sections
- **Always Required**: `a`  
- **Fact-Dependent**: `c` (if `cohort_training = true`), `d` (if `company_equipment = true`), `e` (if `cross_city_move = true` and `support_requested = true`), `f` (if `normally_remote = true`)  
- **Excluded**: `x`, `y` (no explicit policy link)  

## Notes
- Failed submissions (e.g., `e` added with reward 0) indicate sections are not required under those conditions.  
- Prioritize fact-dependent rules over conditional exclusions when conflicts arise.  
- Avoid adding `x` or `y` unless explicitly policy-aligned.