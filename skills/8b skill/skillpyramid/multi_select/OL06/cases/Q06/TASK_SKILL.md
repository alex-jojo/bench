# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with a normally remote profile.

## Possible Strategies
1. Always include **Appointment (a)** and **Onboarding contact (b)** as mandatory sections
2. Add **Remote access (f)** when `normally_remote` is true
3. Include **Referral award (x)** as a default section
4. Exclude sections not tied to the employee's remote work profile

## Retrieved Lessons
- **Appointment (a)** and **Onboarding contact (b)** are always required regardless of other conditions
- **Remote access (f)** is required when `normally_remote` is true
- **Referral award (x)** is included by default in all successful drafts
- **Equipment handover (d)**, **Relocation support (e)**, **Training schedule (c)**, and **Anniversary benefit (y)** are excluded when their conditions are false

## Execution Checklist
- Add section a (Appointment) - Required for all onboarding workflows
- Add section b (Onboarding contact) - Mandatory for initial communication
- Add section f (Remote access) - Required for normally remote employees
- Add section x (Referral award) - Default inclusion in successful drafts
- Do not add sections d, e, c, or y - Their conditions are false for this profile

## Cautions
- Do not assume section requirements based on names alone
- Verify each section's dependency on facts explicitly
- Avoid adding sections for false attributes
- The policy may include untested sections like x, but they should be included by default

Current observations and environment feedback always override this skill.