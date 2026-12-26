# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes and reference data.

## Possible Strategies
1. Analyze employee attributes (cross_city_move, support_requested)
2. Apply section inclusion rules from policy documents
3. Write required sections with reference data fields
4. Validate section completeness before submission

## Retrieved Lessons
- Always include sections A (position/start date) and B (contact details)
- Include section E (relocation details) when both cross_city_move and support_requested are true
- Avoid duplicate sections and ensure field values match reference data

## Execution Checklist
1. Write_section("a", {position: "Project Analyst", start_date: "2027-03-08"})  
   - Required for all employees with valid position/start date data

2. Write_section("b", {contact_name: "Alex Reed", contact_email: "alex.reed@example.org"})  
   - Required for all employees with contact information

3. Write_section("e", {relocation_contact: "Jo Vale", relocation_deadline: "2027-03-15"})  
   - Required when both cross_city_move and support_requested are true

4. submit()  
   - Final submission after verifying all required sections are present

## Cautions
- Do not include sections not triggered by attribute combinations
- Verify field values match reference data exactly
- Reserve submit call for final validation after all sections are written
- Avoid duplicate sections through careful attribute evaluation

Current observations and environment feedback always override this skill.