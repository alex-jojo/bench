

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Initialize an empty draft.
2. Add sections based on the following rules in order of priority.
3. Submit when the draft contains all required IDs exactly once.

## Conditional Rules
- **Always Required:**  
  - Add **a (Appointment)** for all onboarding workflows.  

- **Dependent on Facts:**  
  - If `cross_city_move = true`, add **b (Onboarding contact)**.  
  - If `cohort_training = true`, add **c (Training schedule)**.  
  - If `company_equipment = true`, add **d (Equipment handover)**.  
  - If `support_requested = true`, add **e (Relocation support)**.  
  - If `normally_remote = true`, add **f (Remote access)**.  

- **Unrelated to Facts:**  
  - **x (Referral award)** and **y (Anniversary benefit)** are **not required** in this context.  

## Resolved Cases
- **a (Appointment)**: Universally required (confirmed by reward and policy alignment).  
- **b (Onboarding contact)**: Required when `cross_city_move = true` (observed in trajectory).  
- **d (Equipment handover)**: Required when `company_equipment = true` (explicitly stated in facts).  
- **e (Relocation support)**: **Not required** when `support_requested = false` (observed in trajectory).  
- **c (Training schedule)**: **Not required** when `cohort_training = false` (explicitly stated in facts).  
- **f (Remote access)**: **Not required** when `normally_remote = false` (explicitly stated in facts).  

## Unresolved Alternatives
1. **Relocation Support (e)**:  
   - Could `cross_city_move = true` override `support_requested = false`?  
   - Policy ambiguity remains unresolved.  

2. **Referral Award (x) and Anniversary Benefit (y)**:  
   - No direct policy linkage to the facts.  
   - Their inclusion was rewarded but not justified by the observed conditions.  

3. **Training Schedule (c)**:  
   - Policy may allow alternative training scenarios if `cohort_training = false`, but this is untested.  

## Final Required Sections
For the given instance (`cross_city_move = true`, `company_equipment = true`, `support_requested = false`, `cohort_training = false`, `normally_remote = false`):  
**Required IDs:** `a`, `b`, `d`  
**Excluded IDs:** `c`, `e`, `f`, `x`, `y`  
```