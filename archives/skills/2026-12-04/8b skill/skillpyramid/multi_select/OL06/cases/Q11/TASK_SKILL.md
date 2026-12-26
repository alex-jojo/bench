# Onboarding Letter Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generates an onboarding letter with required sections based on employee attributes, ensuring correct field values from the work order reference.

## Possible Strategies
1. Identify required sections using attribute-based rules from retrieved skills
2. Extract field values from work_order.reference
3. Write sections with correct field values
4. Submit the completed draft

## Retrieved Lessons
- **Section "a" (Position & Start Date)**: Always required (from multi-select-ol06-r09)
- **Section "b" (Contact Information)**: Always required (from multi-select-ol06-r09)
- **Section "d" (Handover Method & Date)**: Required when company_equipment is true (from multi-select-ol06-r09)
- **Section "f" (Access Slot)**: Required when normally_remote is true (from multi-select-ol06-r09)

## Execution Checklist
1. **Write Section "a"** with position and start_date from reference
2. **Write Section "b"** with contact_name and contact_email from reference
3. **Write Section "d"** with handover_method and handover_date from reference
4. **Write Section "f"** with access_slot from reference
5. **Submit** the draft after all required sections are written

## Cautions
- Ensure exact section IDs and field names match the catalog
- Do not include sections not required by attribute rules
- Verify all field values come from the work_order.reference
- Submit only after all required sections are correctly written

Current observations and environment feedback always override this skill.