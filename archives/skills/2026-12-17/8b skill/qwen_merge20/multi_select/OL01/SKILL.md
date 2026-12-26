

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Initialize an empty draft.
2. Add sections based on the following rules, one at a time.
3. Submit when all required sections are added exactly once.

## Conditional Rules
### Mandatory Sections
- **a (Appointment)** is always required for onboarding.  
- **b (Onboarding contact)** is always required for onboarding.  

### Fact-Dependent Sections
- **c (Training schedule)** is required **if** `cohort_training` is **true**.  
- **d (Equipment handover)** is required **if** `company_equipment` is **true**.  
- **e (Relocation support)** is required **if** `support_requested` is **true**.  
- **f (Remote access)** is required **if** `normally_remote` is **true**.  
- **x (Referral award)** and **y (Anniversary benefit)** are required **if** `cross_city_move` is **true**.  

### Exceptions and Precedence
- **e (Relocation support)** is **not** required if `cross_city_move` is **false**, even if `support_requested` is **true**.  
- **d (Equipment handover)** is **not** required if `company_equipment` is **false**.  

## Unresolved Cases
1. **Section e (Relocation support)**: Conflicting evidence exists. While `support_requested = true` mandates it, `cross_city_move = false` may override this requirement. The policy's exact dependency on relocation status remains unresolved.  
2. **Section d (Equipment handover)**: The policy may require it regardless of `company_equipment` if remote work (`normally_remote = true`) is involved, but this is untested.  
3. **Sections x (Referral award)** and **y (Anniversary benefit)**: These are included by default in some cases but lack explicit policy linkage. Their inclusion may depend on unobserved criteria (e.g., employee eligibility, company-wide defaults).  

## Evidence Cited
- **a, b, c, d, e, f, x, y** were added in successful trajectories, with rewards confirming their necessity under specific conditions.  
- **e** was excluded in cases where `cross_city_move = false`, aligning with the policy's conditional dependencies.  
- **d** was excluded when `company_equipment = false`, confirming its dependency on that fact.  

## Final Notes
- This skill applies to the observed conditions in the instance. Generalizations to other cases should be avoided.  
- Conflicts between rules (e.g., `support_requested = true` vs. `cross_city_move = false` for `e`) are unresolved and depend on unobserved policy details.
```