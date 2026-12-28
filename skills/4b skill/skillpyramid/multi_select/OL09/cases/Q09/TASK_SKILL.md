# Onboarding Sections for Cross-City Move

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections based on cross-city move and support requested flags.

## Possible Strategies
- Verify cross_city_move and support_requested flags.
- Map to catalog sections based on policy and facts.

## Retrieved Lessons
- **cross_city_move (true)** → **a (Appointment)** is required for coordination.
- **support_requested (true)** → **e (Relocation support)** is needed.
- **Onboarding contact (b)** is required for the welcome letter.

## Execution Checklist
- **add_section("a")** → Required for cross-city move coordination.
- **add_section("b")** → Required for onboarding contact.
- **add_section("e")** → Required due to relocation support request.

## Cautions
- Policy may differ from literal names; always verify against facts and catalog rules.
- **company_equipment (false)** → **d (Equipment handover)** is not required.
- **cohort_training (false)** → **c (Training schedule)** is not required.
- **normally_remote (false)** → **f (Remote access)** is not required.