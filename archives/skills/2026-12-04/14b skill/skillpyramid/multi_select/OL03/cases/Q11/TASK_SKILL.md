# Onboarding Letter Section Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Section inclusion logic for onboarding letters based on employee attributes and reference data.

## Possible Strategies
Evaluate each catalog section against the employee's attributes (company_equipment, cross_city_move, normally_remote) and reference data to determine inclusion. Write sections with correct fields from the work_order, then submit.

## Retrieved Lessons
- **multi-select-ol03-r12**: Section e (relocation details) is included when cross_city_move is true, even if support_requested is false.
- **multi-select-ol03-r13**: Section f (access slot) is included when normally_remote is true.
- **multi-select-ol03-r15**: Sections a and b are always required regardless of flags.
- **multi-select-ol03-r02**: Section d (handover method/date) is required when company_equipment is true.

## Execution Checklist
1. **Include Section a** (position/start date) always.
2. **Include Section b** (contact info) always.
3. **Include Section d** (handover method/date) if company_equipment is true.
4. **Include Section e** (relocation details) if cross_city_move is true.
5. **Include Section f** (access slot) if normally_remote is true.
6. **Verify fields** are copied directly from work_order.reference.
7. **Submit** only when all required sections are included with correct fields.

## Cautions
- Do not include sections not triggered by the flags (e.g., section x for referral code).
- Avoid duplicates; each required section must be included exactly once.
- Ensure fields are populated from the work_order's reference data, not assumptions.
- The submit() call must be made only when all required sections are correctly included.

Current observations and environment feedback always override this skill.