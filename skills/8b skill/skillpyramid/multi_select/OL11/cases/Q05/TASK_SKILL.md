# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select exactly the sections required by policy for the given employee attributes

## Possible Strategies
1. Check if cohort_training is true - requires section c (Training schedule)
2. Check if normally_remote is true - requires section f (Remote access)
3. Verify no other sections are required based on policy

## Retrieved Lessons
- relocation-support-requirements: Confirms relocation support (e) depends on support_requested, which is false here

## Execution Checklist
- If cohort_training = true → add_section("c")
- If normally_remote = true → add_section("f")
- Do not add other sections (e, d, x, y) as their conditions are not met
- Submit when all required sections are added

## Cautions
- Policy may require sections not directly indicated by facts
- Do not add sections based on assumptions - verify all dependencies
- The order of sections does not matter for task success

Current observations and environment feedback always override this skill.