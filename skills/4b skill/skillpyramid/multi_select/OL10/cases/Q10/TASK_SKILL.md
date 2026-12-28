# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required onboarding sections based on employee profile attributes and company policy.

## Possible Strategies
1. **Identify sections tied to explicit facts**: 
   - `cohort_training = true` → "Training schedule" (c)
   - `support_requested = true` → "Relocation support" (e)
   - `cross_city_move = true` → "Relocation support" (e) is relevant
   - `normally_remote = false` → "Remote access" (f) is not required
   - `company_equipment = false` → "Equipment handover" (d) is not required

2. **Check for policy-dependent sections**:
   - "Appointment" (a) is required for new hires
   - "Onboarding contact" (b) is not explicitly tied to facts
   - "Referral award" (x) and "Anniversary benefit" (y) are untested

## Retrieved Lessons
- **multi-select-ol10-r17**: Relocation support (e) is required when support is requested (true)
- **multi-select-ol10-r01**: Training schedule (c) is required for cohort training (true)
- **multi-select-ol10-r12**: Appointment (a) is required for new hires

## Execution Checklist
- **Add "Appointment" (a)**: Required for onboarding coordination
- **Add "Training schedule" (c)**: Required for cohort training
- **Add "Relocation support" (e)**: Required due to support request and cross-city move
- **Skip "Equipment handover" (d)**: Company is not issuing equipment
- **Skip "Remote access" (f)**: Employee works on-site
- **Skip "Onboarding contact" (b)**: Not explicitly required
- **Skip "Referral award" (x)** and **"Anniversary benefit" (y)**: No policy ties to facts

## Cautions
- **Avoid assuming requirements based on section names**; verify alignment with policy and facts
- **Double-check policy rules** for sections like "Relocation support" (e) and "Training schedule" (c)
- **Do not include untested sections** like "Referral award" (x) or "Anniversary benefit" (y) without explicit policy links