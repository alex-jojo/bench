# Onboarding Section Selection for Cross-City Relocation with Support Request

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select required onboarding sections for employees moving cross-city who have requested relocation support, based on policy rules and fact dependencies.

## Possible Strategies
1. **Always Required**: 
   - **Appointment (a)**: Mandatory for all onboarding workflows.
   - **Equipment handover (d)**: Required when relocation support is requested, regardless of company equipment status.
   - **Relocation support (e)**: Required when both cross-city move and relocation support are requested.

2. **Conditionally Required**:
   - **Referral award (x)**: Included in onboarding workflows when relocation support is requested, per policy examples.

3. **Excluded**:
   - **Remote access (f)**: Not required as the employee does not work remotely.
   - **Training schedule (c)**: Not required as cohort training is explicitly denied and no other training dependency is stated.
   - **Anniversary benefit (y)**: Not required without explicit policy linkage to the current scenario.

## Execution Checklist
- **Check cross_city_move and support_requested flags**: Both are true, triggering sections a, d, e, and x.
- **Add section a (Appointment)**: Always required.
- **Add section d (Equipment handover)**: Required due to relocation support request.
- **Add section e (Relocation support)**: Required for cross-city moves with support requested.
- **Add section x (Referral award)**: Included in onboarding workflows with relocation support.
- **Submit** when all required sections are added and no duplicates exist.

## Cautions
- **Avoid untested sections**: Ensure sections like x and y are only added if policy explicitly ties them to the facts.
- **Verify dependencies**: Confirm that no other sections (e.g., c, b, f) are required based on unobserved policies.
- **Prioritize explicit rules**: Follow direct dependencies (e.g., e for cross_city_move and support_requested) over untested assumptions.

Current observations and environment feedback always override this skill.