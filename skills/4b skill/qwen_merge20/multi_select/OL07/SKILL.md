

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Check `support_requested`**:
   - If `support_requested` is **true**, add **`e` (Relocation support)`**.
   - If `support_requested` is **false**, do **not** add `e`.

2. **Check `company_equipment`**:
   - If `company_equipment` is **true**, add **`d` (Equipment handover)`**.
   - If `company_equipment` is **false**, do **not** add `d`.

3. **Check `normally_remote`**:
   - If `normally_remote` is **true**, add **`f` (Remote access)`**.
   - If `normally_remote` is **false**, do **not** add `f`.

4. **Check `cohort_training`**:
   - If `cohort_training` is **true**, add **`c` (Training schedule)`**.
   - If `cohort_training` is **false**, do **not** add `c`.

5. **Check `cross_city_move`**:
   - If `cross_city_move` is **true**, add **`a` (Appointment)`**.
   - If `cross_city_move` is **false**, do **not** add `a`.

6. **Check if the employee is new** (via `cross_city_move` or `cohort_training`):
   - If **either** is **true**, add **`b` (Onboarding contact)`**.
   - If **neither** is **true**, do **not** add `b`.

## Conditional Rules
- **`a` (Appointment)** is required if the employee is moving (`cross_city_move = true`) or attending cohort training (`cohort_training = true`).  
- **`b` (Onboarding contact)** is required if the employee is new (via `cross_city_move` or `cohort_training`).  
- **`c` (Training schedule)** is required only if `cohort_training = true`.  
- **`d` (Equipment handover)** is required only if `company_equipment = true`.  
- **`e` (Relocation support)** is required only if `support_requested = true`.  
- **`f` (Remote access)** is required only if `normally_remote = true`.  

## Unresolved Cases
- **`c` (Training schedule)**: The policy does not explicitly require it when `cohort_training = true`, but some sources suggest it may be required for onboarding regardless of cohort status.  
- **`x` (Referral award)** and **`y` (Anniversary benefit)**: No direct evidence links these to the facts. They may apply under untested policy rules (e.g., referral programs or anniversary eligibility).  
- **`a` (Appointment)**: Required for onboarding contact, but some sources suggest it is untested and may depend on broader policy assumptions.  

## Final Draft
Add the following sections if their conditions are met:
- `e` (Relocation support) → if `support_requested = true`  
- `d` (Equipment handover) → if `company_equipment = true`  
- `f` (Remote access) → if `normally_remote = true`  
- `c` (Training schedule) → if `cohort_training = true`  
- `a` (Appointment) → if `cross_city_move = true`  
- `b` (Onboarding contact) → if `cross_city_move = true` or `cohort_training = true`  

**Submit** when all required sections are added exactly once, in any order.  
**Do not** add `x` or `y` unless explicitly required by policy.  
```