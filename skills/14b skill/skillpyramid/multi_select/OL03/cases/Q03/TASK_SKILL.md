# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the exact set of onboarding sections required based on employee facts and company policy

## Possible Strategies
Use rule-based evaluation of the five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) against catalog entries, following the company's fixed policy

## Retrieved Lessons
- multi-select-ol03-r03: Equipment-related sections (like "d" Equipment handover) are required when company_equipment is true
- multi-select-ol03-r04: Relocation support sections (like "e") are conditionally required based on cross_city_move and support_requested
- multi-select-ol03-r07: All sections must be evaluated independently against the facts using a rule-based engine

## Execution Checklist
1. Check if company_equipment is true → add "d" Equipment handover if required by policy
2. Evaluate cross_city_move and support_requested → add "e" Relocation support if applicable
3. Verify no other facts apply (cohort_training, normally_remote) → no other sections required
4. Submit the draft with selected sections

## Cautions
- Never add sections based solely on name matching (e.g., "d" is for equipment but might not be required)
- Only add sections explicitly required by the policy rules, not assumptions
- Verify each section against the facts independently

Current observations and environment feedback always override this skill.