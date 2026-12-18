# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct section IDs for an onboarding work order based on employee attributes and company policy.

## Possible Strategies
1. Check if relocation support (section e) is required when support_requested = true
2. Verify equipment handover (section d) when company_equipment = true
3. Confirm training schedule (section c) when cohort_training = true
4. Ensure remote access (section f) when normally_remote = true
5. Add relocation support (section e) when cross_city_move = true and support_requested = true

## Retrieved Lessons
- relocation-support-requirements: Section e is required when support_requested = true, regardless of other factors

## Execution Checklist
- Check if support_requested = true → Add section e
- Verify company_equipment = true → Consider adding section d
- Confirm cohort_training = true → Consider adding section c
- Ensure normally_remote = true → Consider adding section f
- Cross-city move (cross_city_move = true) is already handled by relocation support rule

## Cautions
- Policy may override direct name matches
- Verify each section's conditions independently
- No dependency on cross_city_move for relocation support requirement
- Submit only when draft contains exactly the required section IDs

Current observations and environment feedback always override this skill.