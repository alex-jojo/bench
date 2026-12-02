# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order flags and employee attributes, ensuring all required sections are correctly populated with field values from the reference data.

## Possible Strategies
1. **Evaluate Flags**: Check the work order flags (`cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`, `cohort_training`) to determine required sections.
2. **Map Attributes**: Use employee attributes (e.g., `cross_city_move` = true) to identify which sections are required.
3. **Generate Sections**: Write sections with correct field values from the reference data.
4. **Submit Draft**: Call `submit()` once all required sections are correctly included.

## Retrieved Lessons
- **cross_city_move = true** → Include sections `d` (handover) and `e` (relocation).
- **referral_code = "REF-9618"** → Include section `x` (referral code).
- **position and start_date** → Always required (sections `a`).
- **contact_name and contact_email** → Always required (sections `b`).
- **normally_remote = false** → Exclude section `f` (access slot).

## Execution Checklist
1. **Check Flags**: 
   - `cross_city_move` = true → Include sections `d` and `e`.
   - `referral_code` present → Include section `x`.
2. **Map Fields**:
   - Section `a`: `position` = "Project Analyst", `start_date` = "2027-02-22".
   - Section `b`: `contact_name` = "Robin Hale", `contact_email` = "robin.hale@example.org".
   - Section `d`: `handover_method` = "desk pickup", `handover_date` = "2027-02-19".
   - Section `e`: `relocation_contact` = "Chris Lane", `relocation_deadline` = "2027-03-01".
   - Section `x`: `referral_code` = "REF-9618".
3. **Write Sections**:
   - Use `write_section(section, fields)` for each required section with correct fields.
4. **Submit**:
   - Call `submit()` after all required sections are correctly included.

## Cautions
- Ensure section inclusion is strictly based on flags and attributes.
- Verify field values match the reference data.
- Avoid duplicate sections.
- If a section is excluded, ensure it's not required by the policy.
- Current observations and environment feedback always override this skill.