# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on employee attributes and policy rules.

## Possible Strategies
1. Evaluate each catalog entry against the employee's attributes
2. Apply policy rules for each section independently
3. Ensure no duplicates or missing sections

## Retrieved Lessons
- Relocation support (e) is required only when support_requested = true. Since support_requested is false, section e is not needed.

## Execution Checklist
1. Check if normally_remote = true (it is)
2. Determine if remote access (f) is required for remote workers
3. Verify no other sections apply based on false flags
4. Add section f (Remote access) when normally_remote = true
5. Submit when all required sections are added

## Cautions
- Policy may override intuitive requirements
- Verify each catalog entry's dependencies independently
- No other sections are required with the current flag configuration

Current observations and environment feedback always override this skill.