

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Always Add**:  
   - **a (Appointment)**: Required for all onboarding processes.  
   - **b (Onboarding contact)**: Required for all onboarding processes (confirmed by trajectory rewards).  

2. **Conditional Additions**:  
   - **c (Training schedule)**: Add if `cohort_training = true`.  
   - **d (Equipment handover)**: Add if `company_equipment = true`.  
   - **e (Relocation support)**: Add if `cross_city_move = true` (regardless of `support_requested`).  
   - **f (Remote access)**: Add if `normally_remote = true`.  

3. **Unresolved Options**:  
   - **x (Referral award)** and **y (Anniversary benefit)**: Include if untested policies apply (e.g., default onboarding components), but no explicit conditions are tied to these sections.  

4. **Final Step**: Submit when all required IDs are added once.  

---

## Conditional Rules
- **Always Required**:  
  - `a` is always required (confirmed by reward in all trajectories).  
  - `b` is always required (confirmed by reward in R19 and R14).  

- **Conditional Rules**:  
  - **c**: Required if `cohort_training = true` (observed in R03, R10, R13).  
  - **d**: Required if `company_equipment = true` (observed in R03, R09, R19).  
  - **e**: Required if `cross_city_move = true` (observed in R01, R18, R20; even if `support_requested = false`).  
  - **f**: Required if `normally_remote = true` (observed in R02, R19, R20; policy ambiguity remains).  

- **Excluded Cases**:  
  - **e** is not required if `cross_city_move = false` (e.g., R01, R07).  
  - **x** and **y** are not required if no policy linkage exists (e.g., R07, R19).  

---

## Unresolved Cases
1. **Section x (Referral award)**:  
   - Included in some trajectories (R01, R08, R10) but not tied to explicit facts.  
   - Policy ambiguity: May be a default component or conditional on untested criteria (e.g., role, start date).  

2. **Section y (Anniversary benefit)**:  
   - Included in some trajectories (R01, R10, R13) but no explicit policy linkage.  
   - Policy ambiguity: May depend on untested factors (e.g., start date, anniversary eligibility).  

3. **Section b (Onboarding contact)**:  
   - Always required (confirmed in R19, R14), but some sources (R02) suggest it may be optional.  

4. **Section f (Remote access)**:  
   - Required if `normally_remote = true` (observed in R02, R19, R20), but policy ambiguity persists.  

---

## Notes
- **Conflict Resolution**:  
  - **e** is required if `cross_city_move = true` (overriding `support_requested` in some cases).  
  - **x** and **y** are untested; their inclusion depends on unobserved policies.  
- **Policy Ambiguity**:  
  - **f** and **y** may depend on unstated rules (e.g., remote access for all new hires, anniversary benefits for all onboarding).  
- **Evidence-Based Decisions**:  
  - Always prioritize sections tied to explicit facts (e.g., `e` for `cross_city_move`, `d` for `company_equipment`).  
  - Exclude sections without clear policy linkage (e.g., `x`, `y` unless untested conditions apply).  

```