

```markdown
# Onboarding Work Order Section Selection Skill

## Application Procedure
1. **Initialize** an empty draft array.
2. **Iterate** through the following conditional rules in order of precedence.
3. **Add** the corresponding section ID to the draft if the condition is met.
4. **Submit** the draft when all required sections are included exactly once.

## Conditional Rules

### Required Sections
- **`a` (Appointment)**  
  **Condition**: Always required for onboarding processes, even if not explicitly tied to facts.  
  **Evidence**: Explicitly required for welcome letter preparation.

- **`f` (Remote access)**  
  **Condition**: `normally_remote = true` (employee usually works remotely).  
  **Evidence**: Policy explicitly requires remote access for remote workers.

- **`e` (Relocation support)**  
  **Condition**: `support_requested = true` and `cross_city_move = true`.  
  **Conflict**: If `support_requested = true` but `cross_city_move = false`, policy is ambiguous.  
  **Unresolved**: Whether relocation support is required for cross-city moves regardless of requests.

- **`d` (Equipment handover)**  
  **Condition**: `company_equipment = true` (company issues equipment).  
  **Conflict**: If `company_equipment = true` but `cross_city_move = false`, policy is ambiguous.  
  **Unresolved**: Whether equipment handover is required for non-movers.

- **`c` (Training schedule)**  
  **Condition**: `cohort_training = true` (employee attends cohort training).  
  **Conflict**: If `cohort_training = true` but `normally_remote = false`, policy is ambiguous.  
  **Unresolved**: Whether training schedules are required for non-remote employees.

- **`b` (Onboarding contact)**  
  **Condition**: `cross_city_move = true` or `support_requested = true`.  
  **Unresolved**: Whether onboarding contact is required for non-movers or non-requesters.

### Untested/Unresolved Sections
- **`x` (Referral award)** and **`y` (Anniversary benefit)**  
  **Condition**: No explicit facts link these to the employee's status (e.g., no referrals, no anniversary).  
  **Unresolved**: Whether these are always required or conditional on unmentioned factors.

### Excluded Sections
- **`d` (Equipment handover)**  
  **Condition**: `company_equipment = false` (company does not issue equipment).  
  **Evidence**: Policy explicitly excludes equipment handover when no equipment is issued.

- **`c` (Training schedule)**  
  **Condition**: `cohort_training = false` (employee does not attend cohort training).  
  **Evidence**: Policy explicitly excludes training schedules for non-cohort employees.

## Unresolved Cases
1. **Relocation support (`e`)**:  
   - If `support_requested = true` but `cross_city_move = false`, policy is ambiguous.  
   - Policy may require relocation support for cross-city moves regardless of requests.

2. **Equipment handover (`d`)**:  
   - If `company_equipment = true` but `cross_city_move = false`, policy is ambiguous.  
   - Policy may require equipment handover for non-movers.

3. **Training schedule (`c`)**:  
   - If `cohort_training = true` but `normally_remote = false`, policy is ambiguous.  
   - Policy may require training schedules for non-remote employees.

4. **Referral award (`x`)** and **Anniversary benefit (`y`)**:  
   - No explicit facts link these to the employee's status.  
   - Policy may require these sections universally or under untested conditions.

## Policy Notes
- **No assumption**: An option is not required simply because its name matches an attribute (e.g., "Remote access" does not imply remote work).
- **Evidence-based**: All rules must be derived from the five facts and the provided catalog.
- **Unresolved cases**: If conflicting evidence exists, the skill cannot resolve the ambiguity and must flag it.

## Final Submission
Submit the draft only when it contains **each required section exactly once**, in any order. Missing, extra, or duplicate sections result in task failure.
```