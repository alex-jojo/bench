# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a structured framework for evaluating employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to include/exclude onboarding letter sections, ensuring compliance with policy and reference data.

## Possible Strategies
1. **Attribute Mapping**: Cross-reference employee attributes with catalog section requirements.
2. **Policy Compliance**: Include sections explicitly required by attributes (e.g., training for cohort_training = true, relocation for support_requested = true).
3. **Reference Validation**: Verify section inclusion against reference data and catalog rules.

## Retrieved Lessons
- **Always Required Sections**: Sections `a` (Position/Start Date) and `b` (Contact Info) are mandatory regardless of attributes.
- **Conditional Inclusion**: 
  - `c` (Training) when `cohort_training = true`.
  - `e` (Relocation) when `support_requested = true`.
  - `f` (Access Slot) when `normally_remote = true`.
- **Exclusion Rules**: 
  - `d` (Handover Method) is excluded if `cross_city_move = false`.
  - `x` (Referral Code) is included if `support_requested = true` (though its necessity remains unverified).

## Execution Checklist
1. **Attribute Evaluation**:
   - Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote` from the work order.
2. **Section Inclusion**:
   - Include `a`, `b`, `c`, `e`, `f`, and `x` based on attribute values and reference data.
   - Exclude `d` if `cross_city_move = false`.
3. **Field Validation**:
   - Use reference data to populate fields for included sections (e.g., `training_session`, `relocation_contact`).
   - Ensure no duplicates and that all fields match the work order and catalog.

## Cautions
- **Attribute False Values**: False attributes may not exclude sections if required by multiple attributes; always verify catalog policies.
- **Unverified Sections**: Section `x` (referral code) and `d` (handover method) may require further validation if their inclusion is ambiguous.
- **Policy Prioritization**: Always prioritize sections explicitly required by attributes over untested alternatives.

Current observations and environment feedback always override this skill.