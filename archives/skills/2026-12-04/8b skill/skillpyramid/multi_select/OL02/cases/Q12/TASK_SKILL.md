# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes, ensuring all required sections are included with accurate fields.

## Possible Strategies
1. Always include mandatory sections (a and b) regardless of attributes
2. Use attribute combinations to determine conditional sections (c, d, e, f, g)
3. Write sections with exact field values from the reference data
4. Submit the letter once all required sections are included

## Retrieved Lessons
- **multi-select-ol02-r02**: Sections a (Position/Start Date) and b (Contact Info) are always required
- **multi-select-ol02-r04**: Use attribute-based rules for conditional sections
- **multi-select-ol02-r06**: Reuse shared inclusion logic for section determination
- **multi-select-ol02-r07**: Follow policy constraints for section inclusion

## Execution Checklist
1. **Mandatory Sections** (Always included):
   - Write section `a` with position and start date from reference
   - Write section `b` with contact name and email from reference

2. **Conditional Sections** (Based on attributes):
   - If cross_city_move and support_requested are true: write relocation section with contact and deadline
   - If cohort_training is true: write training section with session and date
   - If company_equipment is true: write equipment section with equipment status
   - If normally_remote is true: write remote work section with remote status
   - If benefit_name is present: write benefits section with voucher name

3. **Validation**:
   - Confirm no duplicate sections
   - Verify fields match reference data
   - Ensure all required sections are included

4. **Submission**:
   - Call submit() when all required sections are written

## Cautions
- Do not include sections outside defined policy conditions
- Avoid duplicate sections by verifying section IDs
- Ensure fields match reference data exactly
- Reserve one call for submission

Current observations and environment feedback always override this skill.