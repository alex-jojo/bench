# Onboarding Letter Conditional Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with conditional sections based on employee attributes while reusing core employee details.

## Possible Strategies
1. Reuse core employee details for sections a and b
2. Include relocation support section e when cross_city_move and support_requested are true
3. Include handover details section d when handover_method or handover_date are present
4. Exclude training and equipment sections when their respective flags are false
5. Submit the completed letter with all required sections

## Retrieved Lessons
- Always include sections a (Position & Start Date) and b (Contact Information) with core employee details
- Include section e (Relocation Support) when both cross_city_move and support_requested are true
- Include section d (Handover Method & Date) when handover_method or handover_date are present in reference data
- Exclude sections c (Training) and g (Benefit Name) when their respective flags are false
- Ensure no duplicate sections in the final draft

## Execution Checklist
1. Write section a with position and start_date from reference data
2. Write section b with contact_name and contact_email from reference data
3. Write section e with relocation_contact and relocation_deadline from reference data
4. Write section d with handover_method and handover_date from reference data
5. Submit the completed draft

## Cautions
- Verify all sections match exact field names and values from reference data
- Do not include sections without proper attribute triggers
- Ensure no duplicate sections in the final draft
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.