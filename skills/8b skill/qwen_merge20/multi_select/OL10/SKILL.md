

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Use `add_section(section_id)` to append one section ID per turn.
3. Submit when the draft contains all required section IDs exactly once.
4. Follow conditional rules based on the five facts: `cross_city_move`, `company_equipment`, `support_requested`, `normally_remote`, and `cohort_training`.

## Conditional Rules

### Mandatory Sections
- **Section a (Appointment)** is always required.  
  - *Condition:* Always apply.  
  - *Evidence:* Reward in all trajectories where added.

### Dependent Sections
- **Section c (Training schedule)** is required if `cohort_training = true`.  
  - *Condition:* `cohort_training = true` → add **c**.  
  - *Evidence:* Trajectory R02, R09, R15.  
- **Section d (Equipment handover)** is required if `company_equipment = true`.  
  - *Condition:* `company_equipment = true` → add **d**.  
  - *Evidence:* Trajectory R04, R10.  
- **Section e (Relocation support)** is required if `support_requested = true` and `cross_city_move = true`.  
  - *Condition:* `support_requested = true` and `cross_city_move = true` → add **e**.  
  - *Evidence:* Trajectory R07, R15.  
- **Section x (Referral award)** is required if `support_requested = true` and `cross_city_move = false`.  
  - *Condition:* `support_requested = true` and `cross_city_move = false` → add **x**.  
  - *Evidence:* Trajectory R15.  

### Excluded Sections
- **Section d (Equipment handover)** is excluded if `company_equipment = false`.  
  - *Condition:* `company_equipment = false` → do not add **d**.  
  - *Evidence:* Trajectory R04, R10.  
- **Section e (Relocation support)** is excluded if `support_requested = false` and `cross_city_move = false`.  
  - *Condition:* `support_requested = false` and `cross_city_move = false` → do not add **e**.  
  - *Evidence:* Trajectory R04, R10.  

### Conditional Inclusions
- **Section y (Anniversary benefit)** is required if the employee starts on or after 2027-09-06 (assumed from initial request).  
  - *Condition:* Start date ≥ 2027-09-06 → add **y**.  
  - *Evidence:* Trajectory R15.  
- **Section f (Remote access)** is required if `normally_remote = true` and `cross_city_move = true`.  
  - *Condition:* `normally_remote = true` and `cross_city_move = true` → add **f**.  
  - *Evidence:* Trajectory R17.  

## Unresolved Cases
1. **Section x (Referral award)**:  
   - Added in some trajectories despite no explicit policy link.  
   - May depend on untested rules (e.g., default inclusion for all new hires).  
   - Conflicts with R03's exclusion if `support_requested = false`.  

2. **Section y (Anniversary benefit)**:  
   - Added in some trajectories without clear policy justification.  
   - May depend on untested rules (e.g., anniversary date or role-specific policies).  

3. **Section e (Relocation support)**:  
   - Required in some cases (`support_requested = true` and `cross_city_move = true`) but excluded in others (e.g., `support_requested = false`).  
   - Policy ambiguity remains unresolved.  

4. **Section f (Remote access)**:  
   - Required in some cases (`normally_remote = true` and `cross_city_move = true`) but excluded in others.  
   - Policy ambiguity remains unresolved.  

## Citations
- **Mandatory Rules:** Trajectories R01, R02, R09, R15.  
- **Dependent Rules:** Trajectories R04, R07, R10, R15.  
- **Excluded Rules:** Trajectories R04, R10.  
- **Unresolved Cases:** Trajectories R03, R04, R15, R17.  
```