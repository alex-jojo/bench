# Onboarding Section Selection by Remote Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required for a normally remote employee with no other relocation factors

## Possible Strategies
1. Always add foundational sections a (Appointment) and b (Onboarding contact)
2. Add remote access section f when normally_remote is true
3. Exclude training and equipment sections when their conditions are false
4. Never include relocation or anniversary sections

## Retrieved Lessons
- onboarding-section-selection-by-relocation-and-remote-conditions: Remote work requires remote access section, always include appointment and onboarding contact

## Execution Checklist
- Add section a (Appointment) - Always required
- Add section b (Onboarding contact) - Always required
- Add section f (Remote access) - Required when normally_remote is true
- Verify no other sections are added

## Cautions
- Assume no relocation factors unless specified
- Prioritize remote-specific sections
- Never include sections x or y
- Maintain exact section order as per policy

Current observations and environment feedback always override this skill.