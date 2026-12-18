

# Onboarding Section Selection Skill

## Application Procedure
1. Start with an empty draft.
2. Add sections based on the following rules, one per turn.
3. Submit when all required sections are added exactly once.

## Conditional Rules
- **Always Required**  
  - **a (Appointment)**: Mandatory for all onboarding workflows (confirmed by multiple sources).  
  - **b (Onboarding contact)**: Required for all new hires (policy default, no explicit fact dependency).  

- **Fact-Driven**  
  - **c (Training schedule)**: Required if `cohort_training = true` (explicit fact dependency).  
  - **d (Equipment handover)**: Required if `company_equipment = true` (explicit fact dependency).  
  - **e (Relocation support)**: Required if `cross_city_move = true` OR `support_requested = true` (policy ambiguity: some sources indicate dependency on relocation status, others on support request).  
  - **f (Remote access)**: Required if `normally_remote = true` (explicit fact dependency).  

- **Unresolved Cases**  
  - **x (Referral award)**: Untested; no explicit policy link to facts.  
  - **y (Anniversary benefit)**: Unresolved; no explicit policy link to facts.  

## Unresolved Alternatives
1. **Section e (Relocation support)**:  
   - Policy may require it for `cross_city_move = true` regardless of `support_requested`.  
   - Conflicting evidence: Some sources indicate it is not required when `support_requested = false` and `cross_city_move = false`.  

2. **Section d (Equipment handover)**:  
   - Added despite `company_equipment = false` in some trajectories, suggesting policy may prioritize relocation logistics over equipment status.  

3. **Sections x and y**:  
   - Included without clear fact linkage; could depend on untested policies (e.g., default inclusion for all hires).  

## Excluded Sections
- **x (Referral award)** and **y (Anniversary benefit)**: Not required based on explicit facts, but included in some trajectories (task failure in R06).  

## Key Takeaways
- **Mandatory sections**: `a` and `b` are always required.  
- **Fact-based dependencies**: `c`, `d`, and `f` are required under explicit conditions.  
- **Policy ambiguity**: `e` depends on unresolved conditions; `x` and `y` lack clear policy linkage.  
- **Task failure**: Including untested sections (e.g., `x`, `y`) or omitting required sections (e.g., `e`) leads to failure.  

## Final Notes
- Prioritize sections tied to explicit facts (`c`, `d`, `f`).  
- Include `a` and `b` as defaults.  
- Avoid adding `e`, `x`, or `y` unless policy explicitly mandates them.  
- Submit only when all required sections are added and no untested sections are included.