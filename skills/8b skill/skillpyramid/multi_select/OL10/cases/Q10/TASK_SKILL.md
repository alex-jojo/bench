# Onboarding Letter Creation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by determining required sections based on employee attributes, populating fields from reference data, and submitting the completed letter.

## Possible Strategies
1. Identify required sections using attribute combinations
2. Extract field values from reference data
3. Validate section requirements against policy constraints
4. Execute write_section calls in correct order
5. Submit the final letter when all sections are properly included

## Retrieved Lessons
- **Section "a" (Position & Start Date):** Always required (confirmed in multiple trajectories)
- **Section "b" (Contact Info):** Always required (confirmed in multiple trajectories)
- **Section "d" (Handover Details):** Required if `cross_city_move` is true (confirmed in R13, R16)
- **Section "e" (Relocation Support):** Required if `support_requested` is true (confirmed in R13, R16)
- **Section "c" (Training):** Excluded when `cohort_training` is false (confirmed in R13), but uncertain when true
- **Section "f" (Access Slot):** Required if `normally_remote` is true (confirmed in R05), but not needed here

## Execution Checklist
1. **Check attributes:** 
   - `cross_city_move` = true
   - `support_requested` = true
   - `cohort_training` = true
   - `normally_remote` = false

2. **Write required sections:**
   - **Section "a"** with fields: position="Design Assistant", start_date="2027-03-15"
   - **Section "b"** with fields: contact_name="Sam Dale", contact_email="sam.dale@example.org"
   - **Section "d"** with fields: handover_method="courier delivery", handover_date="2027-03-15"
   - **Section "e"** with fields: relocation_contact="Jo Vale", relocation_deadline="2027-03-22"

3. **Verify no extra sections:** Ensure no duplicate or unneeded sections are added

4. **Submit:** Call submit() after all required sections are written

## Cautions
- Avoid including section "c" (Training) unless explicitly required by policy
- Ensure all fields match the reference data exactly
- Do not add sections not indicated by the policy
- Verify attribute combinations match the policy constraints

Current observations and environment feedback always override this skill.