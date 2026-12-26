# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter containing mandatory foundational sections and conditional sections based on employee attributes like cross-city moves and relocation support requests.

## Possible Strategies
1. Identify required sections using attribute-based policy
2. Write sections with correct field values from work_order
3. Submit the draft when all required sections are correctly included

## Retrieved Lessons
- Use attribute-based policy from onboarding-section-rules to determine section inclusion
- Include mandatory sections A (Position/Start Date) and B (Contact Info) always
- Add conditional sections C (Training), D (Handover), and E (Relocation) when their respective flags are true
- Ensure exactly one copy of each section with correct field values

## Execution Checklist
1. **Verify Attributes**: Confirm `cohort_training`, `cross_city_move`, and `support_requested` are true
2. **Write Section A**: Position & Start Date with "Design Assistant" and "2027-03-15"
3. **Write Section B**: Contact Info with "Sam Dale" and "sam.dale@example.org"
4. **Write Section C**: Training Session & Date with "TR-5693" and "2027-03-18"
5. **Write Section D**: Handover Method & Date with "courier delivery" and "2027-03-15"
6. **Write Section E**: Relocation Contact & Deadline with "Jo Vale" and "2027-03-22"
7. **Submit Draft**: Call submit() when all required sections are included with correct fields

## Cautions
- Ensure no duplicate sections are added
- Verify all fields match the work_order reference data
- Only include sections when their corresponding attributes are true
- Reserve one call for submit() after all sections are written

Current observations and environment feedback always override this skill.