# Onboarding Section Selection Based on Facts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects required onboarding sections using fact-driven rules for new hires with explicit cohort training and company equipment attributes.

## Possible Strategies
1. Always include sections a (Appointment) and b (Onboarding contact) as foundational requirements
2. Add section c (Training schedule) due to cohort_training being true
3. Add section d (Equipment handover) because company_equipment is true
4. Include section x (Referral award) as a mandatory addition per policy
5. Exclude sections e, f, y based on fact combinations (support_requested=false, cross_city_move=false, normally_remote=false)

## Retrieved Lessons
- From "onboarding-section-selection-based-on-facts": 
  - Mandatory sections a and b for all onboarding
  - Conditional addition of c when cohort_training=true
  - Equipment handover (d) required when company_equipment=true
  - Referral award (x) is always included
- From "multi-select-ol06-r16":
  - Confirmed a and c are required when cross_city_move=true and cohort_training=true
  - Equipment handover (d) is required when company_equipment=true
  - Relocation support (e) and remote access (f) are conditionally added based on other facts

## Execution Checklist
1. Add section a (Appointment) - Required for all onboarding
2. Add section b (Onboarding contact) - Mandatory for new hires
3. Add section c (Training schedule) - cohort_training is true
4. Add section d (Equipment handover) - company_equipment is true
5. Add section x (Referral award) - Always included per policy
6. Verify no other sections (e, f, y) are required based on fact combinations

## Cautions
- Do not add section e (Relocation support) as support_requested and cross_city_move are both false
- Exclude section f (Remote access) since normally_remote is false
- Avoid including section y (Anniversary benefit) without explicit policy justification
- Verify all conditions against the policy rules before adding sections

Current observations and environment feedback always override this skill.