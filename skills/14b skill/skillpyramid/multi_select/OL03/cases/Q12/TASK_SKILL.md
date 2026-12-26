# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees with cross-city moves and relocation support requests using policy-driven rules.

## Possible Strategies
1. Map employee facts to required sections using policy rules
2. Validate against retrieved skill patterns for cross-city relocation with support requests
3. Add required sections sequentially to the draft

## Retrieved Lessons
- From multi-select-ol03-r04: Always include section **a** (Appointment) and **e** (Relocation support) when cross_city_move and support_requested are true
- From multi-select-ol03-r03: Include **d** (Equipment handover) if company_equipment is true
- From multi-select-ol03-r18: Include **c** (Training schedule) if cohort_training is true and **f** (Remote access) if normally_remote is true

## Execution Checklist
1. Confirm employee facts: 
   - `cross_city_move = true`
   - `support_requested = true`
   - `company_equipment = true`
   - `normally_remote = true`
   - `cohort_training = true`

2. Add required sections based on policy:
   - **a** (Appointment) - Required by policy
   - **e** (Relocation support) - Required due to support_requested
   - **d** (Equipment handover) - Required due to company_equipment
   - **c** (Training schedule) - Required due to cohort_training
   - **f** (Remote access) - Required due to normally_remote

3. Submit the draft when all required sections are added

## Cautions
- Never assume sections based on names (e.g., "relocation" in section e)
- Only include sections explicitly required by policy rules
- Always validate against the five defined employee facts

Current observations and environment feedback always override this skill.