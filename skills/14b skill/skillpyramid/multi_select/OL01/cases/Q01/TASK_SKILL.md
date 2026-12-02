# Onboarding Letter Section Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for onboarding letters, ensuring correct section inclusion and field accuracy based on employee flags and company policy.

## Possible Strategies
1. Parse work order flags and reference data
2. Apply policy rules to determine required sections:
   - Always include sections a (position/start date) and b (contact info)
   - Include section d (handover details) only if company_equipment is true
   - Include section c (training details) only if cohort_training is true
   - Include section e (relocation details) only if cross_city_move and support_requested are both true
   - Include section f (access slot) only if normally_remote is true
3. Write each required section with correct field values from the work order
4. Submit the completed draft via submit() call

## Retrieved Lessons
- Always include sections a and b regardless of flags (multi-select-ol01-r01, r02, r08, r12)
- Section d is conditionally required based on company_equipment flag (multi-select-ol01-r12)
- Section f is conditionally required based on normally_remote flag (multi-select-ol01-r02)
- Incorrect field values invalidate the entire letter (multi-select-ol01-r20)
- Sections should only be included if explicitly required by policy (multi-select-ol01-r07)

## Execution Checklist
1. Verify flags from work_order.flags:
   - cohort_training: false
   - company_equipment: false
   - cross_city_move: false
   - support_requested: false
   - normally_remote: false

2. Apply section inclusion rules:
   - Section a: Always required (position, start_date)
   - Section b: Always required (contact_name, contact_email)
   - Section d: Not required (company_equipment = false)
   - Section c: Not required (cohort_training = false)
   - Section e: Not required (cross_city_move = false or support_requested = false)
   - Section f: Not required (normally_remote = false)

3. Write required sections with correct fields:
   - write_section("a", {"position": "Project Analyst", "start_date": "2027-01-11"})
   - write_section("b", {"contact_name": "Sam Dale", "contact_email": "sam.dale@example.org"})

4. Submit the draft:
   - submit()

## Cautions
- Must strictly follow policy rules for section inclusion
- Field values must exactly match work order reference data
- Duplicate sections or incorrect fields result in zero credit
- Must use write_section() exactly once per required section
- Do not include sections not explicitly required by policy
- Current observation flags override any default assumptions

Current observations and environment feedback always override this skill.