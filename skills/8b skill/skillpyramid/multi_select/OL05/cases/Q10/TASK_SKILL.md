# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and writing them with correct fields from the work order reference.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Identify required sections from catalog based on flags
3. Extract field values from work order reference
4. Call write_section for each required section
5. Submit final draft with all correct sections

## Retrieved Lessons
- **Section "a" (Position & Start Date):** Always required (mandatory)
- **Section "b" (Contact Name & Email):** Always required (mandatory)
- **Section "c" (Training Session & Date):** Required if `cohort_training` is true
- **Section "e" (Relocation Contact & Deadline):** Required if both `cross_city_move` and `support_requested` are true
- **Section "f" (Access Slot):** Required if `normally_remote` is true (not needed here)
- **Section "d" (Handover Details):** Required if `company_equipment` is true (not needed here)

## Execution Checklist
1. **Check mandatory sections:** Always include sections "a" and "b"
2. **Evaluate conditional sections:**
   - Write section "c" if `cohort_training` is true
   - Write section "e" if both `cross_city_move` and `support_requested` are true
3. **Extract field values:**
   - Section "a": Use `position` and `start_date` from reference
   - Section "b": Use `contact_name` and `contact_email` from reference
   - Section "c": Use `training_session` and `training_date` from reference
   - Section "e": Use `relocation_contact` and `relocation_deadline` from reference
4. **Call write_section for each required section**
5. **Submit final draft** only after all required sections are correctly written

## Cautions
- Ensure no duplicate sections are added
- Verify field values match work order reference exactly
- Respect the two-attribute maximum for section requirements
- Handle relocation support when both `cross_city_move` and `support_requested` are true
- Do not include sections not required by the policy

Current observations and environment feedback always override this skill.