# Onboarding Section Inclusion Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional document generation for employee onboarding letters based on work order flags and reference data

## Possible Strategies
Evaluate each catalog section against work order flags using inclusion rules from retrieved skills, then populate fields from reference data

## Retrieved Lessons
- **conditional-onboarding-section-inclusion**: Provides framework for evaluating section inclusion based on work order flags
- **multi-select-ol10-r08**: Contains rules for provisional section inclusion based on move, training, and support flags
- **multi-select-ol10-r01**: Defines relocation section inclusion based on cross-city move flag

## Execution Checklist
1. Always include mandatory sections:
   - Section a (position/start date) using `reference.position` and `reference.start_date`
   - Section b (contact details) using `reference.contact_name` and `reference.contact_email`

2. Conditionally include sections based on flags:
   - Section c (training details) if `cohort_training = true` using `reference.training_session` and `reference.training_date`
   - Section e (relocation details) if `cross_city_move = true AND support_requested = true` using `reference.relocation_contact` and `reference.relocation_deadline`

3. Exclude sections not triggered by any flag or reference data fields
4. Verify that each section is written exactly once (no duplicates)
5. Call `submit()` when all required sections are correctly included

## Cautions
- Must avoid adding sections not required by policy
- Ensure field values are copied directly from reference data
- Prevent duplicate sections which result in zero credit
- Section e requires both `cross_city_move` and `support_requested` to be true
- Normally_remote flag (false in this case) does not trigger any section

Current observations and environment feedback always override this skill.