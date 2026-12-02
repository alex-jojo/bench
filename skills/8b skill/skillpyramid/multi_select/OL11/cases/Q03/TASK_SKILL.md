# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate an onboarding letter by selecting required sections based on employee attributes and populating them with reference data from the work order.

## Possible Strategies
1. Evaluate employee attributes against section inclusion rules
2. Extract field values from the reference data
3. Write required sections with exact field names and values
4. Submit the letter when all required sections are correctly included

## Retrieved Lessons
- **Section a (Position & Start Date)**: Always required (confirmed in R01, R02, R05, R08, R09)
- **Section b (Contact Info)**: Always required (confirmed in R01, R02, R05, R08, R09)
- **Section d (Handover Details)**: Required if `company_equipment` is true (confirmed in R07)
- **Section e (Relocation Details)**: Required if `cross_city_move` or `support_requested` is true (confirmed in R01, R02, R09)
- **Section f (Access Slot)**: Required if `normally_remote` is true (confirmed in R02, R08)
- **Section c (Training Details)**: Required only if `cohort_training` is true (confirmed in R01, R09)
- **Section x (Referral Code)**: Not required in this context (confirmed in R02)

## Execution Checklist
1. **Identify required sections** based on current attributes:
   - `company_equipment: true` → include section d
   - `cross_city_move: false` and `support_requested: false` → exclude section e
   - `normally_remote: false` → exclude section f
   - `cohort_training: false` → exclude section c

2. **Extract fields** from reference data:
   - Section a: position "Office Coordinator", start_date "2027-01-25"
   - Section b: contact_name "Robin Hale", contact_email "robin.hale@example.org"
   - Section d: handover_method "courier delivery", handover_date "2027-01-22"

3. **Write sections** using `write_section()` with exact field names and values:
   - write_section("a", {"position": "Office Coordinator", "start_date": "2027-01-25"})
   - write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})
   - write_section("d", {"handover_method": "courier delivery", "handover_date": "2027-01-22"})

4. **Submit** the letter using `submit()` after verifying all required sections are included once with correct fields

## Cautions
- Verify attributes may change between attempts
- Ensure fields match exactly with reference data
- Avoid duplicates (each section must appear exactly once)
- Do not include sections not required by the policy
- Confirm all required sections are included before submission
- The current observation shows `company_equipment: true` which requires section d
- The reference data includes additional fields like benefit_name, but they are not required based on attribute values
- Always validate field values against the reference data before writing

Current observations and environment feedback always override this skill.