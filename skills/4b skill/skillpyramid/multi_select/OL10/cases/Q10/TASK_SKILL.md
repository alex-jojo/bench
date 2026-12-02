# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven determination of required onboarding letter sections based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. **Flag Evaluation**: Check each attribute (e.g., support_requested, cross_city_move) to determine required sections.
2. **Section Mapping**: Apply rules to include sections based on flag combinations:
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section c (Training)**: Required if `cohort_training` is true.
   - **Section d (Handover)**: Required if `cross_city_move` is true.
   - **Section e (Relocation)**: Required if `support_requested` or `cross_city_move` is true.
   - **Section f (Access Slot)**: Required if `normally_remote` is true.
   - **Section g (Benefits)**: Required if `support_requested` is true.
3. **Field Validation**: Ensure all fields match the reference sheet values for included sections.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-policy**: Identifies attribute-based section requirements and ensures flag-driven inclusion.

## Execution Checklist
- [ ] Confirm `cohort_training` is true → include Section c (Training)
- [ ] Confirm `cross_city_move` is true → include Section d (Handover)
- [ ] Confirm `support_requested` is true → include Section e (Relocation) and Section g (Benefits)
- [ ] Confirm `normally_remote` is false → exclude Section f (Access Slot)
- [ ] Include Section a (Position/Start Date) and Section b (Contact Info) always
- [ ] Verify all fields for included sections match reference sheet values
- [ ] Submit draft only after all required sections are correctly included

## Cautions
- Avoid adding sections not triggered by two attributes (e.g., Section f if `normally_remote` is false).
- Verify field values against the reference sheet even if attributes are false.
- Once a wrong section is added, subsequent corrections earn 0 credit.
- Submit only when draft contains exactly the required sections with correct fields.