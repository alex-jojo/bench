# Onboarding Letter Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter by including required sections based on employee attributes, writing sections with exact field values from reference data, and submitting the completed letter.

## Possible Strategies
1. Reuse always-required sections (A and B) for all employees
2. Add conditional sections based on attribute values:
   - Section E (Relocation Info) if cross_city_move is true
   - Section C (Equipment Details) if company_equipment is true
   - Section D (Remote Setup) if normally_remote is true
3. Verify all sections match reference data exactly
4. Submit after all required sections are written

## Retrieved Lessons
- Use always-required-sections for foundational content (sections A and B)
- Include Section E when cross_city_move is true with relocation_contact and relocation_deadline fields
- Add Section C with benefit_name and referral_code when company_equipment is true
- Include Section D with access_slot when normally_remote is true
- Ensure no duplicate sections and all fields match reference data exactly

## Execution Checklist
1. Write section "a" (Position & Start Date) from always-required-sections with:
   - position: "Project Analyst"
   - start_date: "2027-03-22"

2. Write section "b" (Contact Details) from always-required-sections with:
   - contact_name: "Sam Dale"
   - contact_email: "sam.dale@example.org"

3. Since cross_city_move is true, write section "e" (Relocation Info) with:
   - relocation_contact: "Chris Lane"
   - relocation_deadline: "2027-03-29"

4. Since company_equipment is true, write section "c" (Equipment Details) with:
   - benefit_name: "museum pass"
   - referral_code: "REF-4351"

5. Since normally_remote is true, write section "d" (Remote Setup) with:
   - access_slot: "2027-03-22 14:00 UTC"

6. Submit the letter after all sections are written

## Cautions
- Ensure sections are written exactly once per condition
- Verify all fields match reference data exactly
- Do not include sections for attributes that are false
- The letter must contain exactly one copy of every required section with correct fields
- Submit only after all required sections are correctly written

Current observations and environment feedback always override this skill.