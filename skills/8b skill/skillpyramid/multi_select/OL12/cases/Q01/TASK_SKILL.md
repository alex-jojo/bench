# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies required onboarding sections using employee attributes while ensuring mandatory appointment inclusion through reuse.

## Possible Strategies
1. Reuse the always-appointment skill to guarantee section 'a' (Appointment) is included
2. Evaluate conditional requirements based on employee attributes
3. Exclude untested sections (x, y) as per policy constraints

## Retrieved Lessons
- The always-appointment skill ensures section 'a' (Appointment) is mandatory
- The multi-select-ol12-r12 skill indicates section 'b' (Onboarding contact) is always required
- Conditional sections (c, d, e, f) depend on specific attribute combinations
- Untested sections (x, y) must be excluded

## Execution Checklist
1. [add_section("a")] Add mandatory Appointment section
2. [add_section("b")] Add mandatory Onboarding contact section
3. Verify no conditional sections apply (all flags are false)
4. [submit()] Finalize selection

## Cautions
- Do not add sections based on attribute names alone
- Always verify policy constraints before adding sections
- Ensure no untested sections (x, y) are included
- Mandatory sections (a, b) must be included regardless of attribute values

Current observations and environment feedback always override this skill.