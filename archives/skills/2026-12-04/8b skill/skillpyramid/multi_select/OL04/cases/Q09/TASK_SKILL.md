# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes and reference data accuracy.

## Possible Strategies
1. Identify required sections using attribute-based rules
2. Populate sections with exact reference data values
3. Submit the completed letter with validated sections

## Retrieved Lessons
- Always include Section a (Position & Start Date) and Section b (Contact Name & Email)
- Include Section e (Relocation Contact & Deadline) when support_requested is true
- Validate field values match reference data exactly
- Avoid duplicate sections and ensure proper section inclusion based on attributes

## Execution Checklist
1. **Verify Attributes**: Confirm cross_city_move=true and support_requested=true
2. **Write Section a**: 
   - Fields: position="Project Analyst", start_date="2027-03-08"
3. **Write Section b**: 
   - Fields: contact_name="Alex Reed", contact_email="alex.reed@example.org"
4. **Write Section e**: 
   - Fields: relocation_contact="Jo Vale", relocation_deadline="2027-03-15"
5. **Submit Letter**: Final check for exact section inclusion and field accuracy

## Cautions
- Do not include sections based on unsupported attributes
- Ensure all field values match reference data exactly
- Avoid duplicate sections even if attributes change
- Verify section inclusion rules for edge cases with multiple attributes

Current observations and environment feedback always override this skill.