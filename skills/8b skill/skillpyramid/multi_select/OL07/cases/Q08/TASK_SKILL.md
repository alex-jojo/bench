# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by evaluating employee attributes against section inclusion rules, writing required sections with reference data, and submitting the completed letter.

## Possible Strategies
1. Evaluate work_order.flags for attribute combinations (up to two attributes)
2. Always include sections a (position/start date) and b (contact details)
3. Conditionally include section e (relocation details) when support_requested is true
4. Use reference data to populate section fields
5. Submit the letter when all required sections are properly included

## Retrieved Lessons
- **Always Required Sections**: 
  - Section a (position/start date) is always included (from R01, R03, R06)
  - Section b (contact details) is required when normally_remote is true (from R03, R06), but also included in this case due to standard inclusion

- **Conditional Sections**: 
  - Section e (relocation details) is required when support_requested is true (confirmed in R03, R06, R20)
  - Other sections (c/d/f) are excluded based on attribute combinations

- **Field Mapping**: 
  - Use reference data fields directly for section content
  - Ensure no duplicate sections are written

## Execution Checklist
1. **Verify Attributes**: 
   - Check work_order.flags: support_requested=true, normally_remote=false, company_equipment=false, cross_city_move=false, cohort_training=false

2. **Determine Required Sections**: 
   - Always include section a (position/start date)
   - Always include section b (contact details)
   - Include section e (relocation details) due to support_requested=true

3. **Write Sections**: 
   - Call `write_section("a", {position: "Design Assistant", start_date: "2027-03-01"})`
   - Call `write_section("b", {contact_name: "Casey Moss", contact_email: "casey.moss@example.org"})`
   - Call `write_section("e", {relocation_contact: "Jo Vale", relocation_deadline: "2027-03-08"})`

4. **Submit Letter**: 
   - Call `submit()` after all required sections are written

## Cautions
- Do not include sections not triggered by attribute combinations
- Ensure all fields match reference data exactly
- Avoid duplicate sections (only one copy of each required section)
- This strategy assumes consistent policy application across attribute combinations

Current observations and environment feedback always override this skill.