# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee flags and catalog policies.

## Possible Strategies
1. **Evaluate each fact** to determine which sections are required.
2. **Prioritize sections** based on explicit policy links to facts.
3. **Avoid sections** that are not explicitly required by the facts or policy.

## Retrieved Lessons
- **Section "a" (Appointment):** Required for welcoming the employee, as the request explicitly asks to "prepare the welcome letter." 
- **Section "b" (Onboarding contact):** Included in some trajectories but not explicitly tied to the facts. 
- **Section "d" (Equipment handover):** Excluded because company_equipment is false.
- **Section "e" (Relocation support):** Excluded because support_requested is false.
- **Section "f" (Remote access):** Excluded because normally_remote is false.

## Execution Checklist
- **Check "cohort_training":** If true, add "c" (Training schedule). 
- **Check "company_equipment":** If true, add "d" (Equipment handover). 
- **Check "cross_city_move":** If true and support_requested is true, add "e" (Relocation support). 
- **Check "normally_remote":** If true, add "f" (Remote access). 
- **Check "support_requested":** If true, add "e" (Relocation support). 

Add "a" (Appointment) for onboarding logistics. 
Avoid adding "x" (Referral award) and "y" (Anniversary benefit) as they lack explicit policy linkage.

## Cautions
- Flags may not directly map to section requirements; rely on retrieved lessons for accuracy.
- The policy allows flexibility beyond explicit attributes, so verify each section's applicability.
- Submit only when the draft contains each required ID exactly once.