# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with mandatory and conditional sections based on employee attributes, ensuring all fields match reference data exactly.

## Possible Strategies
1. Reuse always-required-sections for foundational sections (Position/Start Date, Contact Information)
2. Include conditional sections based on normally_remote=true attribute
3. Verify all fields match reference data before submission

## Retrieved Lessons
- Always include Sections A (Position/Start Date) and B (Contact Information) via reused skill
- Include Section F (Access Slot) when normally_remote is true
- Include Section X (Referral Code) when normally_remote is true
- Ensure all fields match reference data exactly
- Avoid duplicate sections or incorrect field entries

## Execution Checklist
1. Write Section A with position and start_date from reference data
2. Write Section B with contact_name and contact_email from reference data
3. Since normally_remote is true, write Section F with access_slot value
4. Since normally_remote is true, write Section X with referral_code value
5. Submit draft after verifying all required sections are correctly included

## Cautions
- Do not include sections not required by attribute conditions
- Verify field values match reference data exactly
- Avoid duplicate sections or incorrect field entries
- Reserve one call for submit action

Current observations and environment feedback always override this skill.