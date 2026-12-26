# Onboarding Letter Section Inclusion Based on Employee Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which onboarding letter sections to include based on employee attributes (cohort_training, normally_remote) and reference data, ensuring compliance with policy and reference data.

## Possible Strategies
1. Evaluate employee attributes (cohort_training, normally_remote) against section requirements.
2. Include sections where attributes match, using reference data for field values.
3. Exclude sections not mandated by attributes or reference data.

## Retrieved Lessons
- **onboarding-letter-section-inclusion-based-on-employee-attributes**: Maps attributes to required sections (e.g., training for cohort_training = true, access slot for normally_remote = true).
- **multi-select-ol04-r08**: Requires sections `a` (position/start date), `b` (contact info), `c` (training), and `f` (access slot) based on attributes.
- **multi-select-ol04-r14**: Confirms `a`, `b`, `c`, and `f` are required, while excluding `d` (handover) and `g` (benefits) based on flags.

## Execution Checklist
1. **Check attributes**: 
   - `cohort_training = true` → include section `c` (training).
   - `normally_remote = true` → include section `f` (access slot).
2. **Include always-required sections**: 
   - Section `a` (position/start date) and `b` (contact info) are always required.
3. **Verify reference data**:
   - Use work order fields for section `a` (position, start date), `b` (contact name, email), `c` (training session, date), and `f` (access slot).
4. **Exclude unneeded sections**:
   - Section `d` (handover method) is excluded because `cross_city_move = false`.
   - Section `e` (relocation) is excluded because `support_requested = false`.
   - Section `x` (referral code) is excluded unless explicitly required by policy.

## Cautions
- Sections are required based on up to two attributes; fields must be correctly populated from reference data.
- Avoid duplicates and ensure submission is called once all sections are correctly added.
- Current observations and environment feedback always override this skill.