# Onboarding Sections Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required section IDs for an onboarding work order based on employee profile facts and company policy.

## Possible Strategies
1. Check each catalog entry against the provided facts.
2. Apply company policy to determine which sections are required.
3. Ensure each selected section is relevant to the employee's profile.

## Retrieved Lessons
- Always consider the cross-city move fact when evaluating relocation support.
- Company equipment issuance directly correlates to equipment handover.
- Normal remote work status directly correlates to remote access needs.

## Execution Checklist
- [ ] Check if company_equipment is true → select "d: Equipment handover"
- [ ] Check if cross_city_move is true and support_requested is false → exclude "e: Relocation support"
- [ ] Check if normally_remote is true → select "f: Remote access"
- [ ] Check if new employee → select "a: Appointment"
- [ ] Verify no duplicate sections
- [ ] Ensure all required sections are included

## Cautions
- Do not assume relocation support is required solely based on cross-city move.
- Verify that all selected sections are explicitly required by policy.
- Ensure no sections are added that are not directly supported by the facts.