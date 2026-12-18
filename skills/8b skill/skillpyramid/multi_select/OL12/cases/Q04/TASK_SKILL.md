# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections based on employee attributes and company policy, ensuring mandatory sections are included.

## Possible Strategies
1. Add mandatory section 'a' (Appointment) using always-appointment policy.
2. Evaluate conditional sections based on employee attributes:
   - Add 'c' (Training schedule) if cohort_training is true
   - Add 'd' (Equipment handover) if company_equipment is true
3. Exclude sections not required by policy or facts

## Retrieved Lessons
- Always include 'a' (Appointment) as a mandatory section
- Add 'c' (Training schedule) when cohort_training is true
- Add 'd' (Equipment handover) when company_equipment is true
- Exclude 'b' (Onboarding contact) unless explicitly required by policy

## Execution Checklist
- Add section 'a' (Appointment) using add_section("a")
- Add section 'c' (Training schedule) using add_section("c")
- Add section 'd' (Equipment handover) using add_section("d")
- Submit when all required sections are added

## Cautions
- Do not add sections not explicitly required by policy or facts
- Ensure mandatory sections are added before conditional sections
- Verify all sections align with the provided facts and policy rules

Current observations and environment feedback always override this skill.