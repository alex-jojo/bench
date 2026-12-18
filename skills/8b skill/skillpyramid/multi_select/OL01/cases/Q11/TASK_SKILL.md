# Onboarding Section Selection (Cross-City, Normally Remote)

## Purpose
Determines required onboarding sections for employees moving across cities who work remotely, with company-issued equipment and no relocation support requested.

## Possible Strategies
1. Add mandatory appointment (a) for cross-city moves
2. Include training schedule (c) due to cross-city move and remote work status
3. Add remote access (f) for normally remote employees
4. Include referral award (x) and anniversary benefit (y) for cross-city onboarding
5. Exclude relocation support (e) since support_requested is false

## Retrieved Lessons
- From multi-select-ol01-r02: Cross-city moves without support requests require appointment (a), training schedule (c), and referral award (x)
- From multi-select-ol01-r15: Cross-city moves automatically include remote access (f), referral award (x), and anniversary benefit (y)
- From multi-select-ol01-r12: Company-issued equipment (d) is required when company_equipment is true, but this is overridden by remote work status

## Execution Checklist
- Add section a (Appointment) - Required for all cross-city moves
- Add section c (Training schedule) - Required when cross_city_move is true and cohort_training is false
- Add section f (Remote access) - Required for normally remote employees
- Add section x (Referral award) - Mandatory for cross-city onboarding
- Add section y (Anniversary benefit) - Standard benefit for cross-city moves
- Skip section e (Relocation support) - Support requested is false
- Do not add section d (Equipment handover) - Company equipment is provided remotely

## Cautions
- Do not assume equipment handover (d) is required when normally remote
- Verify all sections align with policy dependencies, not just names
- Ensure cross-city move triggers all associated benefits (x, y)
- Maintain order of operations with appointment scheduling first

Current observations and environment feedback always override this skill.