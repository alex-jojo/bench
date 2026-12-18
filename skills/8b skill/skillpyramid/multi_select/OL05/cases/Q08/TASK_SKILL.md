# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections using fact-based conditional logic while prioritizing policy alignment over direct attribute matching.

## Possible Strategies
1. Always include mandatory sections based on policy
2. Conditionally add sections matching explicit policy rules
3. Exclude sections without clear policy justification

## Retrieved Lessons
- Prioritize policy alignment over direct attribute matching
- Mandatory sections include "a" (Appointment) as baseline
- Conditional inclusion depends on specific policy rules:
  - "e" (Relocation support) when support_requested is true
  - "f" (Remote access) when normally_remote is false

## Execution Checklist
1. Add "a" (Appointment) as mandatory baseline
2. Check if support_requested is true → add "e" (Relocation support)
3. Check if normally_remote is false → add "f" (Remote access)
4. Verify no other sections meet policy conditions
5. Submit when all required sections are added

## Cautions
- Do not assume section requirements based on names alone
- Verify policy alignment for all included sections
- Avoid adding sections without explicit policy justification

Current observations and environment feedback always override this skill.