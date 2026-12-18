

# Onboarding Section Selection Skill

## Application Procedure
1. Start with mandatory sections: **a (Appointment)** and **b (Onboarding contact)**.
2. Evaluate conditional rules based on the five facts:
   - **c (Training schedule)**: Required if `cohort_training` is true **or** `cross_city_move` is true.
   - **f (Remote access)**: Required if `normally_remote` is true.
   - **d (Equipment handover)**: Required if `company_equipment` is true **and** `normally_remote` is false.
   - **e (Relocation support)**: Required if `support_requested` is true **and** `cross_city_move` is true.
3. Add **x (Referral award)** and **y (Anniversary benefit)** only if untested policy conditions are met (e.g., default inclusion).

## Conditional Rules
- **Always required**:  
  - `a` (Appointment)  
  - `b` (Onboarding contact)  

- **Dependent on facts**:  
  - `c` (Training schedule): Add if `cohort_training` is true **or** `cross_city_move` is true.  
  - `f` (Remote access): Add if `normally_remote` is true.  
  - `d` (Equipment handover): Add if `company_equipment` is true **and** `normally_remote` is false.  
  - `e` (Relocation support): Add if `support_requested` is true **and** `cross_city_move` is true.  

- **Untested possibilities**:  
  - `x` (Referral award) and `y` (Anniversary benefit): May be included by default but lack explicit policy justification.  

## Unresolved Cases
1. **Section `d` (Equipment handover)**:  
   - Conflicts when `company_equipment` is true and `normally_remote` is true. Policy may allow or exclude it based on unobserved criteria.  

2. **Section `e` (Relocation support)**:  
   - Required if `support_requested` is true **and** `cross_city_move` is true. However, `e` may be excluded if `cross_city_move` is false, even with `support_requested` true.  

3. **Sections `x` and `y`**:  
   - No direct policy linkage to the facts. Inclusion may depend on untested criteria (e.g., employee eligibility, company defaults).  

## Evidence-Based Guidance
- **Confirmed requirements**:  
  - `a`, `b`, `c`, `f` are consistently required in successful trajectories.  
  - `d` and `e` are conditionally required based on fact combinations.  

- **Excluded cases**:  
  - `d` is excluded if `normally_remote` is true (e.g., remote work setup may negate physical equipment handover).  
  - `e` is excluded if `cross_city_move` is false, despite `support_requested` being true.  

## Final Notes
This skill is specific to the observed conditions in the instance. Unresolved cases (e.g., `d`, `e`, `x`, `y`) require further policy clarification. Always validate against the task's reward feedback and submission outcome.