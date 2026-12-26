# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order attributes and populating fields from reference data with exact values.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include relocation info (section e) if `cross_city_move` and `support_requested` are both true
   - Include access slot (section f) if `normally_remote` is true
   - Include training details (section c) if `cohort_training` is true
   - Include equipment handover (section d) if `company_equipment` is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- From onboarding-letter-section-logic: Mandatory sections (a, b) are always required. Section e is conditionally required when both `cross_city_move` and `support_requested` are true.
- From multi-select-ol11-r17: Section e is reliably tied to `cross_city_move: true` when support is requested.
- From multi-select-ol11-r05: Section e is included with `cross_city_move: true`, and sections a/b are always included.

## Execution Checklist
1. Parse work order flags: 
   - `cross_city_move: true`
   - `support_requested: true`
   - `cohort_training: false`
   - `company_equipment: false`
   - `normally_remote: false`

2. Include mandatory sections:
   - **Section a** (position/start date): Always required
   - **Section b** (contact info): Always required

3. Include conditional sections:
   - **Section e** (relocation info): Required when `cross_city_move` and `support_requested` are both true

4. Verify field values from reference data:
   - Section a: position="Project Analyst", start_date="2027-03-08"
   - Section b: contact_name="Alex Reed", contact_email="alex.reed@example.org"
   - Section e: relocation_contact="Jo Vale", relocation_deadline="2027-03-15"

5. Call `write_section` for each required section with exact field values
6. Submit when all required sections are correctly included

## Cautions
- Duplicate sections are strictly prohibited
- Field values must match reference data exactly (even if section is correctly included)
- Section inclusion depends on up to two attributes per section
- Always include mandatory sections regardless of attribute values
- Verify that `cross_city_move` and `support_requested` are both true before including section e

Current observations and environment feedback always override this skill.