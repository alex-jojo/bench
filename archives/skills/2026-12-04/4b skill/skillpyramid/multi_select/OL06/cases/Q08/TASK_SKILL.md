# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order flags and employee attributes, then generate sections with correct field values from the reference data.

## Possible Strategies
1. **Evaluate section inclusion criteria** against work order flags and employee attributes.
2. **Verify employee attributes** against section requirements.
3. **Generate sections** with correct field values from reference data.

## Retrieved Lessons
- Use work order flags to determine section inclusion.
- Map employee attributes to section requirements.
- Pull field values directly from reference data.

## Execution Checklist
1. **Check work order flags**:
   - `support_requested` is true → include section e (relocation).
   - `cross_city_move` is false → exclude section d (handover).
   - `normally_remote` is false → include section f (access slot).
   - `cohort_training` is false → exclude section c (training).
   - `company_equipment` is false → exclude section g (benefit name).

2. **Include always-required sections**:
   - Section a (position, start date).
   - Section b (contact name, email).

3. **Generate sections with correct fields**:
   - Section a: position = "Design Assistant", start_date = "2027-03-01".
   - Section b: contact_name = "Casey Moss", contact_email = "casey.moss@example.org".
   - Section e: relocation_contact = "Jo Vale", relocation_deadline = "2027-03-08".
   - Section f: access_slot = "2027-03-01 11:00 UTC".
   - Section x: referral_code = "REF-6884".

4. **Submit the draft** after including all required sections with correct fields.

## Cautions
- Only include sections that match inclusion criteria.
- Ensure field values exactly match reference data.
- Avoid duplicate or missing sections.
- Current observations and environment feedback always override this skill.