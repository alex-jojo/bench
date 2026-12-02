# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes, using reusable components for foundational information and conditional sections for specific needs.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact information
2. Add conditional sections based on employee attributes from the work order
3. Validate section inclusion against policy constraints
4. Submit the complete letter when all required sections are correctly included

## Retrieved Lessons
- Use position-start-date-contact-info skill for mandatory sections A and B
- Include Section D (Handover Details) when company_equipment is true
- Avoid adding sections for attributes that are false
- Ensure exactly one copy of each section with correct field values

## Execution Checklist
1. Verify company_equipment flag is true (current observation: true)
2. Write Section D (Handover Details) with handover_method and handover_date from reference
3. Reuse position-start-date-contact-info skill for Sections A (Position/Start Date) and B (Contact Info)
4. Confirm no other conditional sections are required (support_requested=false, normally_remote=false, etc.)
5. Call submit() when all required sections are present with correct fields

## Cautions
- Do not add sections for attributes that are false
- Ensure exactly one copy of each section
- Verify all fields come from the work order reference
- Do not include sections not specified in the policy

Current observations and environment feedback always override this skill.