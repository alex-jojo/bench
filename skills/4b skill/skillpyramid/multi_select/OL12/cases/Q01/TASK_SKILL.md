# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare and submit the onboarding letter by including the correct sections based on work order flags and employee attributes.

## Possible Strategies
1. **Always Required Sections**: Include sections `a` (position, start date) and `b` (contact name, email) regardless of flags.
2. **Conditional Sections**: Include section `f` (access slot, referral code, benefit name) if `normally_remote` is false.
3. **Relocation Sections**: Include section `e` (relocation contact, deadline) if `support_requested` is true or `cross_city_move` is true.
4. **Company Equipment**: Include section `d` (handover method, date) if `company_equipment` is true.

## Retrieved Lessons
- **Always Required Sections**: Sections `a` and `b` are always included based on the policy.
- **Normally Remote Flag**: Section `f` is included when `normally_remote` is false.
- **Support Requested**: Section `e` is included when `support_requested` is true.
- **Cross-City Move**: Section `e` is included when `cross_city_move` is true.

## Execution Checklist
- **Section `a`**: Always required. Fields: position, start_date.
- **Section `b`**: Always required. Fields: contact_name, contact_email.
- **Section `f`**: Required if `normally_remote` is false. Fields: access_slot, referral_code, benefit_name.

## Cautions
- Flags take precedence over attributes. Always verify work order data for field values.
- If `support_requested` is false and `cross_city_move` is false, section `e` is not included.
- Ensure all fields in included sections match the reference data exactly.