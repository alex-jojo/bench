# Onboarding Letter Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Policy-driven section inclusion for onboarding letters based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## Possible Strategies
1. **Flag Analysis**: Identify required sections using the five attributes. 
   - `cross_city_move` (true) → Include section d (Handover).
   - `support_requested` (true) → Include section e (Relocation) and g (Benefits).
   - `support_requested` (true) also triggers section e (Relocation).
   - `normally_remote` (false) → Exclude section f (Access Slot).
   - `cohort_training` (false) → Exclude section c (Training).
2. **Reference Sheet Fallback**: Use reference values for all included sections.
3. **Validation**: Ensure no duplicates, correct fields, and alignment with the reference sheet.

## Retrieved Lessons
- Always include section a (Position/Start Date) and b (Contact Info) as they are always required.
- Section d (Handover) is required for cross-city moves.
- Section e (Relocation) is required for support requests or cross-city moves.
- Section g (Benefits) is required for support requests.
- Exclude sections not mandated by flags (e.g., training if cohort_training is false).

## Execution Checklist
- **Section a (Position/Start Date)**: 
  - Position: "Project Analyst"
  - Start Date: "2027-03-08"
- **Section b (Contact Info)**: 
  - Contact Name: "Alex Reed"
  - Contact Email: "alex.reed@example.org"
- **Section d (Handover)**: 
  - Handover Method: "desk pickup"
  - Handover Date: "2027-03-05"
- **Section e (Relocation)**: 
  - Relocation Contact: "Jo Vale"
  - Relocation Deadline: "2027-03-15"
- **Section g (Benefits)**: 
  - Benefit Name: "book voucher"

## Cautions
- Only include sections explicitly required by flags (e.g., cross_city_move, support_requested).
- Verify that all fields match the reference sheet values for included sections.
- Avoid adding sections not mandated by the policy (e.g., training if cohort_training is false).
- Ensure no duplicates or unnecessary sections are included in the draft.
- Current observations and environment feedback always override this skill.