# Onboarding Section Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required onboarding sections (a-y) by systematically evaluating five factual conditions about the employee.

## Possible Strategies
Evaluate each catalog entry against the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) using explicit policy rules. Add sections that match the policy requirements for the observed facts.

## Retrieved Lessons
- **onboarding-section-selection-policy** (structured evaluation process): Always verify sections against explicit policy rules, never assume requirements based on section names.
- **multi-select-ol08-r18** (section selection based on onboarding facts): Appointment (a) is required for all onboarding tasks regardless of facts, but this must be confirmed against explicit policy.
- **multi-select-ol08-r15** (section selection based on onboarding facts): Avoid adding sections not directly tied to the five facts (e.g., x, y).

## Execution Checklist
1. Check if any of the five facts are true (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. For each catalog entry, determine if it is:
   - Always required (e.g., Appointment a if policy explicitly requires it)
   - Conditionally required based on specific facts
   - Never required (e.g., x, y if no facts apply)
3. Add sections that match policy requirements using add_section
4. Verify selections against the catalog and policy to ensure completeness

## Cautions
- Never assume section requirements based on section names alone
- Always verify against explicit policy rules for each section
- Exclude sections not directly tied to the five factual conditions
- Maintain strict separation between fact evaluation and section inclusion logic

Current observations and environment feedback always override this skill.