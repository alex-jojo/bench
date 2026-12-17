

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add **"a" (Appointment)** first (always required).
3. Check the five facts and apply the following conditional rules in order.
4. Submit when all required sections are added exactly once.

## Conditional Rules
- **Always Required**:  
  - **"a" (Appointment)** is mandatory for all onboarding workflows.  

- **Fact-Driven Rules**:  
  - **If `company_equipment` is true**: Add **"d" (Equipment handover)**.  
  - **If `support_requested` is true**: Add **"e" (Relocation support)**.  
  - **If `cross_city_move` is true**: Add **"b" (Onboarding contact)**.  
  - **If `normally_remote` is true**: Add **"f" (Remote access)**.  

- **Unverified Policies**:  
  - **"y" (Anniversary benefit)** may be included automatically, but its policy is unresolved.  
  - **"x" (Referral award)** is untested; its inclusion depends on unconfirmed criteria.  

## Unresolved Cases
1. **"b" (Onboarding contact)**: Some sources claim it is always required, while others indicate it is conditionally tied to `cross_city_move`.  
2. **"e" (Relocation support)**: Conflicting evidence exists—some cases omit it despite `support_requested = true`, while others require it.  
3. **"d" (Equipment handover)**: Added in some cases when `company_equipment = false`, contradicting direct fact-based expectations.  
4. **"x" and "y"**: No explicit policy links to the five facts; their inclusion remains speculative.  

## Evidence-Based Exclusions
- **"e" (Relocation support)** is not required if `support_requested = false` (confirmed by task failure in R16).  
- **"d" (Equipment handover)** is not required if `company_equipment = false` (confirmed by R01 and R05).  
- **"c" (Training schedule)** and **"f" (Remote access)** are not required in this case, despite `cohort_training = true` or `normally_remote = true` (confirmed by R04 and R15).  

## Notes
- Conflicting rules (e.g., "b" vs. "e" requirements) apply under different conditions. If the facts overlap, prioritize the rule with explicit evidence.  
- Failed submissions (e.g., missing "d" or "e") indicate the need to re-evaluate fact-driven rules.  
- Unresolved cases (e.g., "x" and "y") should be avoided unless policy updates clarify their conditions.  
```