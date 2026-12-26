# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven selection of onboarding letter sections based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. Evaluate each section's inclusion criteria against the five attributes.
2. Include sections if they meet criteria based on up to two attributes.
3. Use reference sheet values for fields.
4. Exclude sections not required by flags.

## Retrieved Lessons
- Always include section a (Position/Start Date) and section b (Contact Info).
- Include section e (Relocation) if support_requested is true.
- Include section g (Benefits) if support_requested is true.
- Exclude sections c (Training), d (Handover), and f (Access Slot) based on flag values.

## Execution Checklist
1. **Section a (Position/Start Date)**:
   - Required: Always
   - Fields: position = "Design Assistant", start_date = "2027-03-01"
   - Action: write_section("a", {"position": "Design Assistant", "start_date": "2027-03-01"})

2. **Section b (Contact Info)**:
   - Required: Always
   - Fields: contact_name = "Casey Moss", contact_email = "casey.moss@example.org"
   - Action: write_section("b", {"contact_name": "Casey Moss", "contact_email": "casey.moss@example.org"})

3. **Section e (Relocation)**:
   - Required: support_requested is true
   - Fields: relocation_contact = "Jo Vale", relocation_deadline = "2027-03-08"
   - Action: write_section("e", {"relocation_contact": "Jo Vale", "relocation_deadline": "2027-03-08"})

4. **Section g (Benefits)**:
   - Required: support_requested is true
   - Fields: benefit_name = "book voucher"
   - Action: write_section("g", {"benefit_name": "book voucher"})

5. **Submit**:
   - Action: submit()

## Cautions
- Follow flag-driven inclusion strictly to avoid duplicates or exclusions.
- Verify all fields match reference sheet values.
- Do not include sections not required by flags (e.g., training if cohort_training is false).
- Current observations and environment feedback always override this skill.