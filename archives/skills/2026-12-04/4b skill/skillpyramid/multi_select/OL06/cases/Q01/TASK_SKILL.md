# Onboarding Letter Section Inclusion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes and work order flags, ensuring all required sections are correctly populated with reference data.

## Possible Strategies
1. **Evaluate each section's inclusion criteria** against the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) and the work order's reference data.
2. **Check flags** to determine required sections:
   - **Section a (Position/Start Date)**: Always required if the work order contains position and start date.
   - **Section b (Contact Details)**: Always required if contact name and email are present.
   - **Section f (Access Slot)**: Required when normally_remote is false (employee works on-site).
   - **Section x (Referral Code)**: Required if referral_code is present in the reference data.
3. **Exclude sections** not required by policy, such as training (c), relocation support (d), or benefit name (g), unless explicitly triggered by flags.

## Retrieved Lessons
- **multi-select-ol06-r20**: Section a and b are always required if their fields are present. Section f is required when normally_remote is false.
- **multi-select-ol06-r14**: Section x is required if referral_code is present in the reference data.
- **multi-select-ol06-r18**: Sections a, b, d, e are included when support_requested is true, but in this case, support_requested is false, so these are excluded.

## Execution Checklist
1. **Check flags**:
   - `cohort_training` is false → Section c is excluded.
   - `company_equipment` is false → No equipment-related section is included.
   - `cross_city_move` is false → Section d is excluded.
   - `support_requested` is false → Section e is excluded.
   - `normally_remote` is false → Section f is included.
2. **Verify reference data**:
   - Section a: position and start_date are present → include.
   - Section b: contact_name and contact_email are present → include.
   - Section f: access_slot is present → include.
   - Section x: referral_code is present → include.
3. **Write sections** with correct fields:
   - `write_section("a", {position: "Project Analyst", start_date: "2027-01-11"})`
   - `write_section("b", {contact_name: "Sam Dale", contact_email: "sam.dale@example.org"})`
   - `write_section("f", {access_slot: "2027-01-11 11:00 UTC"})`
   - `write_section("x", {referral_code: "REF-9211"})`
4. **Submit** the draft after all required sections are correctly included.

## Cautions
- Ensure attribute evaluations align with work order data.
- Avoid including sections not required by policy.
- If a section is incorrectly included, subsequent correct calls will earn 0 credit.
- Always verify field values match the reference data to avoid errors.