# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with required sections based on employee attributes and reference data, ensuring field accuracy and policy compliance.

## Possible Strategies
1. Evaluate employee attributes to determine required sections
2. Extract field values from reference data
3. Write sections using write_section tool
4. Submit the completed letter

## Retrieved Lessons
- Always include Section a (Position & Start Date) and Section b (Contact Name & Email)
- Include Section e (Relocation Contact & Deadline) when support_requested is true
- Verify all fields match reference data exactly
- Avoid duplicate sections and unnecessary additions

## Execution Checklist
1. **Check Attributes**: Confirm support_requested is true (current observation shows it is)
2. **Write Section a**: Use position "Design Assistant" and start_date "2027-03-01"
3. **Write Section b**: Use contact_name "Casey Moss" and contact_email "casey.moss@example.org"
4. **Write Section e**: Use relocation_contact "Jo Vale" and relocation_deadline "2027-03-08"
5. **Submit Letter**: Call submit() after all required sections are written

## Cautions
- Ensure no sections are added based on incorrect attributes
- Verify all field values match reference data exactly
- Do not include duplicate sections
- Reserve one call for submission

Current observations and environment feedback always override this skill.