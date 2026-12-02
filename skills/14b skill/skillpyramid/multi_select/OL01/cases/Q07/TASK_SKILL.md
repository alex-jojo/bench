# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required sections for an onboarding letter based on employee attributes (cross_city_move, support_requested, etc.) and populate them with accurate data from the work_order.reference.

## Possible Strategies
1. Evaluate each catalog section against the employee's attributes using company policy rules
2. Prioritize sections triggered by cross_city_move (true in this case)
3. Verify field values from work_order.reference for each required section
4. Write sections in any order but ensure no duplicates

## Retrieved Lessons
- Cross-city move (cross_city_move: true) triggers inclusion of relocation-related sections
- Section inclusion depends on attribute combinations (up to two attributes per section rule)
- Field accuracy is critical - incorrect values invalidate section credit

## Execution Checklist
1. Check work_order.flags for attribute values:
   - cross_city_move: true
   - support_requested: false
   - normally_remote: false
   - cohort_training: false
   - company_equipment: false

2. Apply policy to determine required sections:
   - **Section a (Position & Start Date):** Always required (observed in all successful steps)
   - **Section b (Contact Info):** Always required (observed in all successful steps)
   - **Section d (Handover Details):** Always required (observed in successful steps)
   - **Section e (Relocation Details):** Not required (support_requested is false, though cross_city_move is true)
   - **Section c (Training Details):** Not required (cohort_training is false)
   - **Section f (Access Slot):** Not required (normally_remote is false)

3. Extract field values from work_order.reference:
   - position: "Project Analyst"
   - start_date: "2027-02-22"
   - contact_name: "Robin Hale"
   - contact_email: "robin.hale@example.org"
   - handover_method: "desk pickup"
   - handover_date: "2027-02-19"

4. Write sections using write_section() with exact field values
5. Submit when all required sections are correctly included

## Cautions
- Must use exact field values from reference data
- Duplicate sections earn zero credit
- Incorrect field values invalidate section credit
- Section inclusion depends on attribute combinations (check policy rules)
- Current observation overrides any assumptions about section requirements

Current observations and environment feedback always override this skill.