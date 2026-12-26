# Onboarding Letter Generator Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by selecting required sections based on employee attributes and writing them with correct fields from reference data.

## Possible Strategies
1. Identify mandatory sections 'a' (Position/Start Date) and 'b' (Contact Information) that are always included
2. Use attribute-based rules to determine conditional sections when support_requested is true
3. Write sections with exact field values from reference data
4. Submit the completed letter with all required sections

## Retrieved Lessons
- Always include sections 'a' and 'b' regardless of attributes
- When support_requested is true, include relocation support section with relocation_contact and relocation_deadline
- When benefit_name is present, include benefits section with benefit_name and referral_code
- Ensure exactly one copy of each required section with correct fields

## Execution Checklist
1. Verify support_requested is true in work_order.flags
2. Write section 'a' with position and start_date from reference.data
3. Write section 'b' with contact_name and contact_email from reference.data
4. Write relocation support section with relocation_contact and relocation_deadline
5. Write benefits section with benefit_name and referral_code
6. Confirm no duplicate sections exist
7. Call submit() when all required sections are written correctly

## Cautions
- Do not include sections outside defined policy conditions
- Ensure fields match reference data exactly
- Reserve one call to finish with submit()
- Current observations always override pre-defined sections

Current observations and environment feedback always override this skill.