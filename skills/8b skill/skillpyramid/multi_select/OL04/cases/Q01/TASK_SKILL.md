# Onboarding Section Selection by Relocation and Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by the employee's attributes while strictly following policy dependencies.

## Possible Strategies
1. Always add sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section e (Relocation support) only if support_requested is true
3. Add section f (Remote access) only if normally_remote is true
4. Exclude sections c (Training schedule) and d (Equipment handover) when their conditions are false
5. Never include sections x (Referral award) or y (Anniversary benefit)

## Retrieved Lessons
- Prioritize relocation/remote conditions over equipment/training flags
- Maintain strict policy linkage between facts and sections
- Exclude sections without direct policy justification

## Execution Checklist
- Add section a (Appointment) - Required by policy
- Add section b (Onboarding contact) - Required by policy
- Verify draft contains exactly ['a', 'b'] before submitting

## Cautions
- Do not add sections without explicit policy justification
- Strictly follow the required order of section addition
- Ensure no duplicates or missing sections in the final draft
- Always verify policy dependencies before adding sections

Current observations and environment feedback always override this skill.