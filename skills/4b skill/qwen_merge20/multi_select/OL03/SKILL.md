

```markdown
# Onboarding Letter Preparation Skill

## Application Procedure
1. **Determine Required Sections**: Use the employee's attributes to decide which sections are required based on the policy and reference data.
2. **Write Sections**: For each required section, use the exact field values from the reference data. Ensure each section is written exactly once.
3. **Submit**: Only call `submit()` when the draft contains exactly one copy of every required section with all fields correct. No duplicates or incorrect fields are allowed.

## Conditional Rules
- **Section a (Position/Start Date)**: Always required. Include `position` and `start_date` fields.
- **Section b (Contact Info)**: Always required. Include `contact_name` and `contact_email` fields.
- **Section c (Training)**: Required if `cohort_training = true`. Include `training_session` and `training_date` fields.
- **Section d (Handover)**: Required if `cross_city_move = true`. Include `handover_method` and `handover_date` fields.
- **Section e (Relocation)**: Required if `support_requested = true`. Include `relocation_contact` and `relocation_deadline` fields.
- **Section f (Access Slot)**: Required if `normally_remote = true`. Include `access_slot` field with the exact value from the reference (`2027-09-06 14:00 UTC`).
- **Section g (Equipment)**: Required if `company_equipment = true`. Include `equipment_details` field. **Note**: This is untested and may not be required in this case.

## Field Accuracy
- All fields in a section must match the reference values exactly. Incorrect values (e.g., wrong date in `access_slot`) invalidate the section, even if the section ID is correct.

## Duplicate Prevention
- Each required section must appear exactly once in the draft. Duplicate sections (e.g., two copies of section `a`) are invalid and result in a failed submission.

## Unresolved Cases
- **Section g (Equipment)**: The policy does not explicitly require this section when `company_equipment = true`. Its inclusion is untested and may depend on other attributes not specified in the current work order.
- **Section x (Referral Code)**: Included in the draft but not required by any attribute. Its inclusion may be an untested possibility.
- **Section d (Handover)**: Required when `cross_city_move = true`, but the policy does not explicitly confirm this in all cases. Its inclusion may depend on untested attributes.

## Policy Compliance
- The policy enforces that sections are included based on attributes, and each section must be written exactly once with correct fields. The reference sheet provides values for all sections, but the agent must determine which are required based on the attributes.

## Example Workflow
1. **Check Attributes**: 
   - `cohort_training = true` → Include section `c`.
   - `support_requested = true` → Include section `e`.
   - `normally_remote = true` → Include section `f`.
   - `cross_city_move = false` → Exclude section `d`.
   - `company_equipment = true` → Section `g` is untested.
2. **Write Sections**: 
   - `write_section("a", {"position": "Design Assistant", "start_date": "2027-06-14"})`
   - `write_section("b", {"contact_name": "Robin Hale", "contact_email": "robin.hale@example.org"})`
   - `write_section("c", {"training_session": "2027-06-14 11:00 UTC", "training_date": "2027-06-14"})`
   - `write_section("e", {"relocation_contact": "Pat North", "relocation_deadline": "2027-06-21"})`
   - `write_section("f", {"access_slot": "2027-09-06 14:00 UTC"})`
3. **Submit**: Call `submit()` only after all required sections are correctly included once.

## Notes
- **Access Slot**: Must match the reference value exactly. Incorrect values (e.g., "2028-07-17") result in task failure.
- **Duplicates**: Any duplicate sections (e.g., two copies of section `a`) are invalid and result in a failed submission.
- **Unresolved Cases**: The inclusion of sections like `g` or `x` remains unverified and may require further policy clarification.
```