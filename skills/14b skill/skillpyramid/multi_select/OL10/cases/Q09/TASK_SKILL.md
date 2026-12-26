# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct onboarding sections (a-y) based on employee attributes and company policy rules, ensuring each selection is explicitly justified by policy.

## Possible Strategies
1. Evaluate each catalog entry against the five defined facts using policy rules
2. Add sections only when there is explicit policy justification
3. Avoid assumptions based on section names or common expectations
4. Check each catalog entry independently against the facts

## Retrieved Lessons
- From "onboarding-section-selection-logic": Sections must be selected based on explicit policy rules, not assumptions about section names or common expectations
- From "multi-select-ol10-r10": Relocation support (e) is required when cross_city_move and support_requested are both true
- From "multi-select-ol10-r19": When support_requested is true, Relocation support (e) must be included

## Execution Checklist
1. Check if cross_city_move = true AND support_requested = true → Add section e (Relocation support)
2. Check if company_equipment = true → Add section d (Equipment handover)
3. Check if cohort_training = true → Add section c (Training schedule)
4. Check if normally_remote = true → Add section f (Remote access)
5. Do not add sections a, b, x, or y unless explicitly required by policy (no evidence supports their inclusion in this case)

## Cautions
- Do not add sections based on assumptions about their names (e.g., "Onboarding contact" [b] is not explicitly required by policy)
- Only add sections with explicit policy justification
- Avoid including sections like x (Referral award) or y (Anniversary benefit) unless directly linked to facts by policy

Current observations and environment feedback always override this skill.