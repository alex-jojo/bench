# Onboarding Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional section inclusion for onboarding letters based on employee attributes and company policy.

## Possible Strategies
Evaluate each catalog section against inclusion policy using rules derived from historical data. Write required sections with correct field values from reference data, then submit when all required sections are included.

## Retrieved Lessons
- **multi-select-ol03-r02**: Confirms sections a (position/start date) and b (contact info) are always required. Section d (handover method/date) is required when `company_equipment` is true.
- **multi-select-ol03-r09**: Reinforces that section d is required when `company_equipment` is true.
- **multi-select-ol03-r15**: Confirms sections a and b are universally required regardless of flags.

## Execution Checklist
1. **Parse flags**: Confirm `company_equipment` is true (current profile).
2. **Include universal sections**:
   - **Section a**: Use `position` and `start_date` from reference.
   - **Section b**: Use `contact_name` and `contact_email` from reference.
3. **Include conditional sections**:
   - **Section d**: Use `handover_method` and `handover_date` from reference since `company_equipment` is true.
4. **Exclude other sections**: No need for sections c (training), e (relocation), or f (access slot) due to false flags.
5. **Submit**: Ensure draft contains only sections a, b, and d with correct fields.

## Cautions
- Do not include sections not explicitly required by policy (e.g., referral codes or benefits).
- Duplicate sections or incorrect field values invalidate the letter.
- Always verify field values directly from the current work_order.reference.

Current observations and environment feedback always override this skill.