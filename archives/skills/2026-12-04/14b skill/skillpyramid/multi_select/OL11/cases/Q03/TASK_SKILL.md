# Onboarding Letter Section Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document generation for onboarding letters based on work order flags (company_equipment, cross_city_move, etc.) and exact field value matching from reference data.

## Possible Strategies
1. Always include mandatory sections (position/start date, contact info)
2. Evaluate work order attributes to determine conditional sections:
   - Include equipment handover (section d) when company_equipment is true
   - Include training details (section c) if cohort_training is true
   - Include relocation info (section e) if cross_city_move and support_requested are true
   - Include access slot (section f) if normally_remote is true
3. Copy field values verbatim from reference data for all included sections
4. Ensure each required section is included exactly once with correct fields
5. Verify no duplicate sections are added

## Retrieved Lessons
- **onboarding-letter-section-logic**: Core logic for conditional section inclusion based on attributes
- **multi-select-ol11-r03**: Equipment-related sections (like d) are prioritized when company_equipment is true
- **multi-select-ol11-r12**: Relocation sections (e) are conditionally included based on cross_city_move and support_requested

## Execution Checklist
1. Always write sections a (position/start date) and b (contact info) with fields from reference
2. When company_equipment is true, write section d (equipment handover) with handover_method and handover_date from reference
3. Verify all field values match reference data exactly (e.g., "courier delivery" for handover_method)
4. Avoid adding sections for attributes not met (e.g., no training details when cohort_training is false)
5. Submit only when all required sections are included exactly once with correct fields

## Cautions
- Must verify field values against work_order.reference (e.g., "Jo Vale" for relocation_contact)
- Duplicate sections are strictly prohibited
- Section inclusion depends on up to two attributes per section
- Always include mandatory sections regardless of attribute values
- Current observation shows company_equipment is true, so focus on equipment-related sections

Current observations and environment feedback always override this skill.