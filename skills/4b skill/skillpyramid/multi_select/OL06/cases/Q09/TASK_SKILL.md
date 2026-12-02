# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags.

## Possible Strategies
1. **Cross-City Move (true)**: Include section `d` (handover method, date) and section `e` (relocation contact, deadline).
2. **Support Requested (true)**: Include section `e` (relocation contact, deadline).
3. **Normally Remote (false)**: Exclude section `f` (access slot).
4. **Cohort Training (false)**: Exclude section `c` (training session).
5. **Company Equipment (false)**: Exclude section `g` (benefit name).
6. **Always Required**: Include sections `a` (position, start date) and `b` (contact details).
7. **Referral Code (present)**: Include section `x` (referral code).

## Retrieved Lessons
- **cross_city_move = true** → Include section `d` (handover method, date) and `e` (relocation contact, deadline).
- **support_requested = true** → Include section `e` (relocation contact, deadline).
- **normally_remote = false** → Exclude section `f` (access slot).
- **cohort_training = false** → Exclude section `c` (training session).
- **company_equipment = false** → Exclude section `g` (benefit name).
- **always required** → Include sections `a` (position, start date) and `b` (contact details).
- **referral_code present** → Include section `x` (referral code).

## Execution Checklist
1. **Section a (Position/Start Date)**: Always required. Include fields `position` and `start_date`.
2. **Section b (Contact Details)**: Always required. Include fields `contact_name` and `contact_email`.
3. **Section d (Handover)**: Required when `cross_city_move` is true. Include fields `handover_method` and `handover_date`.
4. **Section e (Relocation)**: Required when `support_requested` is true. Include fields `relocation_contact` and `relocation_deadline`.
5. **Section x (Referral Code)**: Required when `referral_code` is present. Include field `referral_code`.

## Cautions
- Ensure field values match reference data when sections are included.
- Avoid adding sections not required by attributes.
- Cross-city move and support requested directly dictate inclusion of relocation-related sections.
- Normally remote status determines inclusion of access slot section.
- Policy ambiguities may exist for company equipment and training sessions, but they are excluded based on current flags.