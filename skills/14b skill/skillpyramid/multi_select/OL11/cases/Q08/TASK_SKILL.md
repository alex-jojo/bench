# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by conditionally including sections based on work order flags (normally_remote, cross_city_move, support_requested, company_equipment, cohort_training) and ensuring exact field value matching from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include training details if `cohort_training` is true
   - Include relocation info if `cross_city_move` and `support_requested` are both true
   - Include access slot if `normally_remote` is true or `cohort_training` is true
   - Include equipment handover if `company_equipment` is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- **onboarding-letter-section-logic**: Provides logic for conditional section inclusion based on attributes. Mandatory sections (a, b) are always included. Conditional sections depend on specific attribute combinations.
- **multi-select-ol11-r05**: Indicates focus on `support_requested` for section inclusion, but confirms mandatory sections (a, b) are always included regardless of attributes.
- **multi-select-ol11-r20**: Confirms mandatory sections (a, b, c) are always included, but highlights the need for exact field matching from reference data to avoid rewards of 0.

## Execution Checklist
1. Parse work order attributes: `support_requested: true`, `cross_city_move: false`, `normally_remote: false`, `company_equipment: false`, `cohort_training: false`
2. Evaluate conditional sections:
   - `cross_city_move` and `support_requested` both true → include relocation info (e) ❌ (cross_city_move is false)
   - `normally_remote` or `cohort_training` true → include access slot (f) ❌ (both false)
   - `company_equipment` true → include equipment handover (d) ❌ (false)
   - `cohort_training` true → include training details (c) ❌ (false)
3. Include mandatory sections:
   - Position/start date (a): Always required ✅
   - Contact info (b): Always required ✅
4. Copy fields from reference data:
   - Section a: `position: "Design Assistant"`, `start_date: "2027-03-01"`
   - Section b: `contact_name: "Casey Moss"`, `contact_email: "casey.moss@example.org"`
5. Verify no duplicate sections are added
6. Submit when all required sections are included with correct fields

## Cautions
- Strictly follow inclusion rules to avoid extra/duplicate sections, which invalidate the letter
- Field values must match reference data exactly (even if section is correctly included)
- `support_requested: true` alone does not trigger non-mandatory sections unless paired with other attributes (e.g., `cross_city_move: true`)
- Always include mandatory sections (a, b) regardless of attribute values

Current observations and environment feedback always override this skill.