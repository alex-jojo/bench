# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter with conditional sections based on employee attributes and submit the completed draft.

## Possible Strategies
1. Reuse foundational sections for position/start date and contact info
2. Include conditional sections based on attribute combinations
3. Validate section inclusion against policy rules
4. Submit the completed letter when all sections are correctly written

## Retrieved Lessons
- Use always-required-sections-a-b for mandatory sections
- Include conditional sections based on attribute combinations (max 2 attributes)
- Verify field values match reference data exactly
- Avoid duplicate sections or missing required elements

## Execution Checklist
1. Reuse sections a and b from always-required-sections-a-b with:
   - Position: "Design Assistant"
   - Start Date: "2027-03-01"
   - Contact Name: "Casey Moss"
   - Contact Email: "casey.moss@example.org"

2. Check attribute conditions:
   - support_requested: true
   - cross_city_move: false
   - No other attributes are true

3. Since support_requested is true but cross_city_move is false, relocation support section (D) is not included per policy

4. No other conditional sections are triggered (cohort_training, company_equipment, normally_remote are all false)

5. Confirm draft contains exactly sections a and b with correct fields

6. Call submit() when all required sections are correctly written

## Cautions
- Ensure sections are only included if triggered by at most two attributes
- Verify field values match reference data exactly
- Avoid duplicate sections or missing required sections
- Confirm submission occurs only after all sections are correctly written

Current observations and environment feedback always override this skill.