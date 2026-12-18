

# Onboarding Section Selection Skill

## Application Procedure
1. Begin with an empty draft.
2. Add sections one at a time using `add_section(section_id)`.
3. Submit the draft when all required sections are included exactly once.
4. Follow conditional rules in order of priority to avoid conflicts.

## Conditional Rules
- **Always required**:  
  - **a (Appointment)**: Mandatory for all onboarding processes.  
  - **b (Onboarding contact)**: Required if `cross_city_move = true` or `support_requested = true`.  
  - **c (Training schedule)**: Required if `cohort_training = true`.  
  - **d (Equipment handover)**: Required if `company_equipment = true`.  
  - **e (Relocation support)**: Required if `support_requested = true` or `cross_city_move = true`.  
  - **f (Remote access)**: Required if `normally_remote = true`.  

- **Excluded**:  
  - **x (Referral award)** and **y (Anniversary benefit)**: Not tied to any fact in the policy. Add only if explicitly stated in company-specific rules (not supported by this skill).  

## Unresolved Cases
1. **Relocation support (e)**:  
   - Conflicting evidence suggests `e` may be required if `cross_city_move = true` regardless of `support_requested`. This remains unresolved.  
   - If `support_requested = false` and `cross_city_move = false`, `e` is not required.  

2. **Equipment handover (d)**:  
   - `d` is required if `company_equipment = true`, but some trajectories omit it despite this condition. This may indicate untested exceptions.  

3. **Remote access (f)**:  
   - `f` is required if `normally_remote = true`, but some trajectories omit it even when this condition is met. This may indicate untested exceptions.  

4. **Onboarding contact (b)**:  
   - Some sources suggest `b` is always required, while others link it to `cross_city_move` or `support_requested`. This remains unresolved.  

## Example Workflow
1. Add **a** (Appointment) first.  
2. If `cross_city_move = true`, add **b** and **e**.  
3. If `support_requested = true`, add **e**.  
4. If `cohort_training = true`, add **c**.  
5. If `company_equipment = true`, add **d**.  
6. If `normally_remote = true`, add **f**.  
7. Submit when all required sections are added.  

## Notes
- **Never add** `x` or `y` unless explicitly stated in company-specific policies.  
- If a section is omitted despite a fact being true (e.g., `company_equipment = true` but `d` is missing), it may indicate an untested policy exception.  
- Conflicts between rules (e.g., `b` and `e`) should be resolved by checking which condition applies first.  

---  
This skill synthesizes all observed patterns, prioritizes fact-based rules, and explicitly notes unresolved ambiguities.