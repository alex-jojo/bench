# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections by applying rule-based logic to employee facts, ensuring compliance with company policy.

## Possible Strategies
Use a rule engine to map employee facts to policy-mandated sections, prioritizing:
- Mandatory sections (a, b)
- Conditional sections (c, d, e)
- Excluded sections (x, y)

## Retrieved Lessons
- **multi-select-ol03-r02**: Always verify rule engine output against all five employee facts
- **multi-select-ol03-r03**: Equipment and relocation sections require explicit policy justification
- **multi-select-ol03-r04**: Never assume sections based on name matches (e.g., "relocation" in section e)
- **multi-select-ol03-r07**: Include section c when cohort_training=true, section d when company_equipment=true, and section e when cross_city_move=true AND support_requested=true

## Execution Checklist
1. Confirm mandatory sections:
   - Add section **a** (Appointment)
   - Add section **b** (Onboarding contact)
2. Check conditional requirements:
   - Add section **c** (Training schedule) if `cohort_training=true`
   - Add section **d** (Equipment handover) if `company_equipment=true`
   - Add section **e** (Relocation support) if `cross_city_move=true` AND `support_requested=true`
3. Exclude sections:
   - Never include **x** (Referral award) or **y** (Anniversary benefit) unless explicitly required by policy
4. Validate against facts:
   - Ensure no sections are added without explicit policy justification
   - Verify against all five defined employee facts

## Cautions
- Avoid assuming section requirements based on section names alone
- Strictly follow fact-to-policy mappings
- Never include sections without explicit rule engine justification
- Always validate against all five employee facts

Current observations and environment feedback always override this skill.