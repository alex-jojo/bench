# Onboarding Letter Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate onboarding letters by selecting and populating sections according to company policy rules that evaluate employee flags and reference data.

## Possible Strategies
1. Use policy rules to determine required sections based on flags (support_requested, cross_city_move, etc.)
2. For each required section, extract field values from work_order.reference
3. Append sections to draft using write_section() with exact field mappings
4. Submit when all required sections are correctly included

## Retrieved Lessons
- Section inclusion is determined by flag logic (e.g., support_requested=true requires relocation support sections)
- Fields must be copied directly from work_order.reference without modification
- Duplicate sections or missing required sections result in zero credit

## Execution Checklist
1. Evaluate each catalog section against policy rules using flags:
   - If support_requested=true, include relocation support sections (requires cross_city_move=true)
   - If company_equipment=true, include equipment issuance sections
   - If normally_remote=true, include remote work setup sections
   - If cohort_training=true, include training details sections
2. For each required section:
   - Map fields from work_order.reference (e.g., position, start_date, contact_name, etc.)
   - Use write_section() with exact field names and values
3. Ensure no extra or duplicate sections are added
4. Call submit() when all required sections are correctly appended

## Cautions
- Do not assume section requirements beyond policy rules
- Verify field values are copied directly from reference data
- Submission fails if any required section is missing or contains errors
- Duplicate sections invalidate the entire letter

Current observations and environment feedback always override this skill.