# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required section IDs for onboarding workflows based on employee attributes and policy dependencies

## Possible Strategies
1. Check cohort_training flag for training schedule (c)
2. Evaluate cross_city_move and support_requested for relocation support (e)
3. Verify company_equipment for equipment handover (d)
4. Assess normally_remote for remote access (f)

## Retrieved Lessons
- Section e (Relocation support) requires support_requested = true
- Section c (Training schedule) is required when cohort_training = true
- Section d (Equipment handover) depends on company_equipment = true
- Section f (Remote access) depends on normally_remote = true

## Execution Checklist
- Check if cohort_training is true → Add section c
- Check if support_requested is true → Add section e (currently false)
- Check if company_equipment is true → Add section d (currently false)
- Check if normally_remote is true → Add section f (currently false)

## Cautions
- Follow exact policy dependencies rather than assumptions
- No section should be added unless explicitly required by policy
- Avoid adding sections for attributes that are false

Current observations and environment feedback always override this skill.