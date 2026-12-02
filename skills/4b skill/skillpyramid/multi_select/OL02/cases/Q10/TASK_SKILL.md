# Onboarding Letter Section Inclusion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and reference data.

## Possible Strategies
1. Identify always-required sections (a, b) based on fixed policy
2. Include conditional sections (c, d, e) based on attribute values
3. Exclude sections (g, x) when not explicitly required
4. Verify section fields match reference data

## Retrieved Lessons
- Always-required sections: a (position, start_date), b (contact_name, contact_email)
- Conditional sections: 
  - c (training) if cohort_training is true
  - d (handover) if cross_city_move is true
  - e (relocation) if cross_city_move is true or support_requested is true
- Fixed policy: No duplicate sections, field values must match reference data

## Execution Checklist
1. Write section a with position="Design Assistant" and start_date="2027-03-15"
2. Write section b with contact_name="Sam Dale" and contact_email="sam.dale@example.org"
3. Write section c with training_session="TR-5693" and training_date="2027-03-18"
4. Write section d with handover_method="courier delivery" and handover_date="2027-03-15"
5. Write section e with relocation_contact="Jo Vale" and relocation_deadline="2027-03-22"
6. Call submit() when all required sections are correctly included

## Cautions
- Verify all section fields match reference data exactly
- Avoid including section f (access slot) when normally_remote is false
- Do not include section g (benefit_name) when not explicitly requested
- Ensure no section is included more than once
- Current observations always override this skill