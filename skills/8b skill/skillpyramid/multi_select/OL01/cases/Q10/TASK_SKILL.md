# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and writing them with correct fields from the reference data.

## Possible Strategies
1. Identify required sections using attribute combinations (cohort_training, cross_city_move, support_requested)
2. Extract field values from work_order.reference
3. Write sections using write_section tool with exact field names and values
4. Submit the letter when all required sections are correctly written

## Retrieved Lessons
- Use attribute-based rules from onboarding-section-inclusion-rules to determine section requirements
- Reuse mandatory sections "a" and "b" for position/start date and contact details
- Include conditional sections based on attribute combinations:
  - "c" (Training Session & Date) when cohort_training is true
  - "e" (Relocation Support) when cross_city_move or support_requested is true
  - "x" (Referral Code) when support_requested is true
- Ensure fields match reference data exactly

## Execution Checklist
1. Verify mandatory sections "a" and "b" are included via reuse of position-start-date-contact-details
2. Check if cohort_training is true → write_section("c", {training_session: "TR-5693", training_date: "2027-03-18"})
3. Check if cross_city_move or support_requested is true → write_section("e", {relocation_contact: "Jo Vale", relocation_deadline: "2027-03-22", handover_method: "courier delivery", handover_date: "2027-03-15"})
4. Check if support_requested is true → write_section("x", {referral_code: "REF-7155"})
5. Confirm all sections have correct fields matching reference data
6. Call submit() when all required sections are written with correct fields

## Cautions
- Do not add sections not required by attribute rules
- Fields must match reference data exactly
- Duplicate sections are rejected even with correct fields
- Submission must occur after all sections are correctly written
- The letter must contain exactly one copy of every required section

Current observations and environment feedback always override this skill.