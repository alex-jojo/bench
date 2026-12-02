# Onboarding Letter Sections Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on work order flags and employee attributes, ensuring correct field values from the reference data.

## Possible Strategies
1. **Evaluate flags for section inclusion criteria**: Check flags like `support_requested`, `cross_city_move`, and `normally_remote` to determine required sections.
2. **Verify employee attributes for section requirements**: Use attributes like `cohort_training` and `company_equipment` to identify mandatory sections.
3. **Map required sections to reference data**: Ensure field values align with the reference data for included sections.
4. **Write valid sections using `write_section`**: Append sections with correct fields if they meet inclusion criteria.
5. **Submit complete letter**: Call `submit` when all required sections are included with correct fields.

## Retrieved Lessons
- **multi-select-ol11-r18**: Section `d` (handover) is included when `support_requested` is true. However, in this case, `support_requested` is false, so section `d` is not required.
- **multi-select-ol11-r15**: Sections `a` (position/start_date) and `b` (contact info) are always required.
- **multi-select-ol11-r18**: Section `f` (access slot) is included when `normally_remote` is false, which is true in this case.

## Execution Checklist
1. **Check flags**: 
   - `support_requested` is false → section `d` is not required.
   - `cross_city_move` is false → section `e` (relocation) is not required.
   - `normally_remote` is false → section `f` (access slot) is required.
2. **Verify attributes**:
   - `cohort_training` is false → section `c` (training) is not required.
   - `company_equipment` is false → no equipment section is needed.
3. **Map required sections**:
   - Section `a` (position/start_date): Use `position` and `start_date` from reference.
   - Section `b` (contact info): Use `contact_name` and `contact_email` from reference.
   - Section `f` (access slot): Use `access_slot` from reference.
4. **Write sections**:
   - Call `write_section("a", {position: "Project Analyst", start_date: "2027-01-11"})`.
   - Call `write_section("b", {contact_name: "Sam Dale", contact_email: "sam.dale@example.org"})`.
   - Call `write_section("f", {access_slot: "2027-01-11 11:00 UTC"})`.
5. **Submit**: Call `submit()` after all required sections are correctly included.

## Cautions
- **Flags and attributes may override reference data**: Always validate field values against the reference sheet.
- **Avoid duplicate sections**: Only include each required section once.
- **Check for untested possibilities**: If section inclusion is uncertain, refer to the policy's "always required," "never required," or "required according to at most two attributes" criteria.
- **Current observations and environment feedback always override this skill**: Adjust based on real-time data and feedback.