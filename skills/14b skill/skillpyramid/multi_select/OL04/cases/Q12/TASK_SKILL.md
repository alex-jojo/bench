# Onboarding Letter Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Document-generation for employee onboarding letters based on flag conditions and reference data

## Possible Strategies
1. Evaluate each catalog section against flag conditions using policy rules
2. Write sections with correct fields from reference data
3. Submit when all required sections are complete

## Retrieved Lessons
- onboarding-letter-section-policy: Universal rule for section inclusion based on flag logic and reference data accuracy
- onboarding-section-inclusion-policy: Abstract rule for section inclusion based on flag logic and reference data accuracy

## Execution Checklist
1. Check flags: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
2. Map flags to required sections per policy:
   - Relocation section required if cross_city_move and support_requested
   - Training section required if cohort_training
   - Equipment section required if company_equipment
   - Remote work section required if normally_remote
3. For each required section, extract fields from work_order.reference
4. Use write_section with exact field names and values from reference data
5. Submit when all required sections are written with correct fields

## Cautions
- First-write accuracy is critical - draft cannot be edited
- Duplicates or extra sections disqualify the letter
- Section order is unrestricted but must be complete
- Must use reference data fields exactly as provided

Current observations and environment feedback always override this skill.