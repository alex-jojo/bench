# Onboarding Section Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee profile flags and catalog rules.

## Possible Strategies
Evaluate each catalog entry against the five facts. Sections dependent on true facts apply, while others are determined by fixed policy.

## Retrieved Lessons
- **Section a (Appointment)**: Required for new hires regardless of remote status.
- **Section b (Onboarding contact)**: Necessary for onboarding a new employee, regardless of location.
- **Section d (Equipment handover)**: Mandatory if company_equipment is true.
- **Section e (Relocation support)**: Required if cross_city_move is true and support_requested is true.
- **Section f (Remote access)**: Required if normally_remote is true.

## Execution Checklist
- **Check a (Appointment)**: Required for new hires. Add if the employee is new.
- **Check b (Onboarding contact)**: Required for onboarding. Add regardless of remote status.
- **Check d (Equipment handover)**: Add only if company_equipment is true.
- **Check e (Relocation support)**: Add if cross_city_move is true and support_requested is true.
- **Check f (Remote access)**: Add if normally_remote is true.

## Cautions
- Do not assume section requirements based on names alone. Verify against fixed policy and fact dependencies.
- Ensure no duplicates or missing sections. Submit only when all required sections are included exactly once.