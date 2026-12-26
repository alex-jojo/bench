# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections based on employee attributes and company policy rules.

## Possible Strategies
1. Evaluate each catalog entry against the five facts using company policy
2. Prioritize sections that align with employee attributes like normally_remote
3. Avoid assumptions based solely on section names matching facts

## Retrieved Lessons
- Remote Access (f) is required when normally_remote is true (evidence from R01, R02, R04, R13)
- Appointment (a) may be a mandatory standard section (evidence from R08, R13)
- Equipment handover (d) is conditionally required based on company_equipment status (evidence from R01, R04)
- Relocation support (e) is excluded when support_requested is false (evidence from R01, R04)
- Referral award (x) and Anniversary benefit (y) are not justified by the current facts (evidence from R01, R04)

## Execution Checklist
1. Confirm normally_remote status (true in this case) to add Remote access (f)
2. Check company_equipment status (false) to exclude Equipment handover (d)
3. Verify support_requested status (false) to exclude Relocation support (e)
4. Evaluate if Appointment (a) is a mandatory standard section based on policy
5. Exclude Referral award (x) and Anniversary benefit (y) as they lack fact justification

## Cautions
- Do not assume section requirements based solely on matching keywords
- Always verify against explicit policy rules
- Avoid adding sections that depend on unconfirmed facts
- The policy may require sections (like a) as standard even without explicit fact dependencies

Current observations and environment feedback always override this skill.